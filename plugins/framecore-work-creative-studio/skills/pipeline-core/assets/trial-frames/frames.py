#!/usr/bin/env python3
"""Trial frames: one still per direction, on one sheet, so the user chooses with their eyes.

  python3 frames.py init trial/ --frame 9:16 --count 3     # frames.json and one empty page per direction
  python3 frames.py sheet trial/                           # check, render, write trial/sheet.png

frames.json (paths are relative to it):
  {"frame": "9:16", "directions": [
    {"name": "Night shift", "wow": "The whole street lights up from one oven door", "at": "0:04",
     "swap": "open at night: a bakery that opens at seven has no such light", "breaks": "", "file": "1.html"}]}

"file" is a self-contained HTML page or SVG drawn at the frame's size, or a finished picture (PNG, JPG, WebP).
"wow" is the one moment people will retell, in the user's language; "at" is optional (a still has no time).
"swap" answers the logo swap: the words of the brief the picture is built on, which an ordinary competitor cannot sign. When
the brief names nothing beyond the category, leave it empty and put the one fact to ask for in "ask" beside "frame". "breaks" stands in exactly one direction, the wild one: the rule of
the category it breaks. A user who wants none: "wild": false beside "frame".
Python's standard library and an installed Chrome or Chromium; no network. The sheet is a proposal, not a render.
Exit codes: 0 written, 1 the frames need work (nothing written), 2 bad input or no browser.
"""
import argparse
import html
import importlib.util
import json
import os
import pathlib
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time

SIZES = {'9:16': (1080, 1920), '16:9': (1920, 1080), '1:1': (1080, 1080), '4:5': (1080, 1350), '2.39:1': (1912, 800),
         'A': (1240, 1754)}
PICTURES = {'.png', '.jpg', '.jpeg', '.webp'}
WOW_MAX = 140
# A moment is something that happens. These words only praise it.
PRAISE = re.compile(r'\b(wow|stunning|amazing|epic|breathtaking|spectacular|efektown\w*|spektakularn\w*|niesamowit\w*|'
                    r'zapierając\w*)\b', re.I)
REMOTE = re.compile(r'''(?:\bsrc\s*=\s*["']?|<link\b[^>]*\bhref\s*=\s*["']?|url\(\s*["']?|@import\s+["'])\s*(?:https?:)?//''', re.I)
CHECKER = pathlib.Path(__file__).resolve().parents[3] / 'workflow-orchestrator/assets/environment-check/check_environment.py'


class InputError(Exception):
    pass


def find_browser(explicit=None):
    """The same places Studio's environment check looks in."""
    spec = importlib.util.spec_from_file_location('studio_environment_check', CHECKER)
    module = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    return next((path for path, _ in module.browser_candidates(explicit) if os.access(path, os.X_OK)), None)


def load(folder):
    path = folder / 'frames.json'
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except FileNotFoundError:
        raise InputError(f'{path} not found; start with: frames.py init {folder}')
    except ValueError as error:
        raise InputError(f'{path} is not valid JSON: {error}')
    if not isinstance(data, dict) or data.get('frame') not in SIZES:
        raise InputError('"frame" must be one of ' + ', '.join(SIZES))
    items = data.get('directions')
    if not isinstance(items, list) or not 2 <= len(items) <= 4 or not all(isinstance(i, dict) for i in items):
        raise InputError('"directions" must hold two to four entries')
    return data


def problems(folder, data):
    """What must be fixed before the user sees the sheet."""
    found, wows, files, swaps, wild = [], {}, {}, {}, []
    for number, item in enumerate(data['directions'], 1):
        name, wow, file = (str(item.get(key) or '').strip() for key in ('name', 'wow', 'file'))
        if not name:
            found.append(f'{number}: no name')
        if not wow:
            found.append(f'{number}: no wow moment; say in one sentence what happens that people will retell')
        elif len(wow) > WOW_MAX:
            found.append(f'{number}: the wow moment has {len(wow)} characters (at most {WOW_MAX}); one moment, not the plot')
        elif PRAISE.search(wow):
            found.append(f'{number}: "{PRAISE.search(wow).group(0)}" praises the moment; say what is seen instead')
        if wow and wow.lower() in wows:
            found.append(f'{number}: the same wow moment as {wows[wow.lower()]}; that is one direction in two looks')
        wows.setdefault(wow.lower(), number)
        swap = str(item.get('swap') or '').strip()
        if not swap and not str(data.get('ask') or '').strip():
            found.append(f'{number}: no answer to the logo swap; name in "swap" the words of the brief that a competitor could '
                         'not sign, or replace the direction. Only when the brief names nothing beyond the category: "ask"')
        elif swap and swap.lower() in swaps:
            found.append(f'{number}: the same answer to the logo swap as {swaps[swap.lower()]}')
        if swap:
            swaps.setdefault(swap.lower(), number)
        if str(item.get('breaks') or '').strip():
            wild.append(number)
        path = folder / file
        if not file or not path.is_file():
            found.append(f'{number}: no picture ({file or "no file named"})')
            continue
        content = path.read_bytes()
        if content in files:
            found.append(f'{number}: the same picture as {files[content]}')
        files.setdefault(content, number)
        kind = path.suffix.lower()
        if kind in PICTURES:
            continue
        if kind not in {'.html', '.htm', '.svg'}:
            found.append(f'{number}: {file} is neither HTML, SVG nor a picture')
        elif REMOTE.search(content.decode('utf-8', 'replace')):
            found.append(f'{number}: {file} loads something from the network; put it next to the page')
        elif 'DRAW THE WOW MOMENT HERE' in content.decode('utf-8', 'replace'):
            found.append(f'{number}: {file} is still the empty page')
    if data.get('wild') is False and wild:
        found.append('safe-only sheet: leave "breaks" empty on every direction')
    if data.get('wild') is not False and len(wild) != 1:
        found.append('no wild direction; one of them must break a rule of the category, named in "breaks"' if not wild else
                     f'{len(wild)} wild directions ({", ".join(map(str, wild))}); keep one, so the user can compare')
    return found


def png_size(path):
    head = path.read_bytes()[:24]
    return struct.unpack('>II', head[16:24]) if head[:8] == b'\x89PNG\r\n\x1a\n' else None


def shoot(browser, page, out, width, height):
    """Screenshot one local page. The network is cut off, so a frame looks the same everywhere."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        shot = pathlib.Path(tmp) / 'shot.png'
        command = [browser, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--no-first-run', '--mute-audio',
                   '--no-default-browser-check', '--use-mock-keychain', '--password-store=basic', '--disable-extensions',
                   '--force-device-scale-factor=1', '--allow-file-access-from-files', '--proxy-server=127.0.0.1:9',
                   '--virtual-time-budget=3000', f'--window-size={width},{height}', f'--screenshot={shot}',
                   f'--user-data-dir={tmp}/profile', page.resolve().as_uri()]
        if hasattr(os, 'geteuid') and os.geteuid() == 0:    # Chrome refuses its sandbox as root (containers)
            command.insert(1, '--no-sandbox')
        process = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        end, last = time.time() + 45, -1
        while time.time() < end:                            # some builds write the file and never exit
            size = shot.stat().st_size if shot.exists() else -1
            if process.poll() is not None or (size > 0 and size == last):
                break
            last = size
            time.sleep(0.2)
        if process.poll() is None:
            process.terminate()
            try:
                process.wait(5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        if not shot.exists() or not png_size(shot):
            raise InputError(f'the browser made no picture of {page.name}')
        shutil.copyfile(shot, out)


def sheet_page(data, pictures, width, height):
    count = len(pictures)
    cell = min(620, (2000 - 60 * (count + 1)) // count) if height > width else (900 if count != 3 else 600)
    columns = 2 if count in (2, 4) and width >= height else count
    cards = []
    for number, (item, picture) in enumerate(zip(data['directions'], pictures), 1):
        at = f' <span>{html.escape(str(item["at"]))}</span>' if item.get('at') else ''
        cards.append(f'<figure><img src="{html.escape(picture.resolve().as_uri())}"><figcaption><b>{number}. '
                     f'{html.escape(str(item["name"]))}</b>{at}<p>{html.escape(str(item["wow"]))}</p></figcaption></figure>')
    rows = -(-count // columns)
    page_width = columns * cell + (columns + 1) * 60
    page_height = rows * (round(cell * height / width) + 290) + 60
    return page_width, page_height, (
        '<!doctype html><meta charset="utf-8"><style>*{box-sizing:border-box;margin:0}'
        'body{background:#808080;color:#fff;font:30px/1.3 Inter,system-ui,"Segoe UI",Helvetica,Arial,sans-serif;'
        f'display:grid;grid-template-columns:repeat({columns},{cell}px);gap:0 60px;padding:60px;align-content:start}}'
        f'figure{{height:{round(cell * height / width) + 290}px}}'
        f'img{{display:block;width:{cell}px;height:{round(cell * height / width)}px;object-fit:contain;background:#6b6b6b}}'
        'b{font-size:36px}span{margin-left:12px}figcaption{padding-top:20px}p{margin-top:6px}</style>' + ''.join(cards))


def cmd_init(args):
    folder = pathlib.Path(args.folder)
    if (folder / 'frames.json').exists():
        raise InputError(f'{folder / "frames.json"} exists; edit it or use another folder')
    folder.mkdir(parents=True, exist_ok=True)
    width, height = SIZES[args.frame]
    names = [f'{number}.html' for number in range(1, args.count + 1)]
    taken = [name for name in names if (folder / name).exists()]
    if taken:
        raise InputError(f'{folder} already holds {", ".join(taken)}; use another folder')
    for name in names:
        (folder / name).write_text(
            '<!doctype html>\n<meta charset="utf-8">\n<style>\n  * { box-sizing: border-box; margin: 0 }\n'
            f'  body {{ width: {width}px; height: {height}px; overflow: hidden; position: relative }}\n</style>\n'
            '<!-- DRAW THE WOW MOMENT HERE: the finished picture of that second, still, with the real words -->\n', encoding='utf-8')
    (folder / 'frames.json').write_text(json.dumps({'frame': args.frame, 'ask': '', 'directions': [
        {'name': '', 'wow': '', 'at': '', 'swap': '', 'breaks': '', 'file': name} for name in names]}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{folder / "frames.json"} and {", ".join(names)} ({width}x{height}): fill them, then run: frames.py sheet {folder}')
    return 0


def cmd_sheet(args):
    folder = pathlib.Path(args.folder)
    data = load(folder)
    found = problems(folder, data)
    if found:
        print('NOT READY\n' + '\n'.join('- ' + line for line in found))
        return 1
    browser = find_browser(args.browser)
    if not browser:
        raise InputError('no Chrome or Chromium found; describe each frame in words and say it is a description')
    width, height = SIZES[data['frame']]
    pictures = []
    for number, item in enumerate(data['directions'], 1):
        source = folder / item['file']
        if source.suffix.lower() in PICTURES:
            pictures.append(source)
            continue
        out = folder / f'frame-{number}.png'
        shoot(browser, source, out, width, height)
        pictures.append(out)
    drawn = [p for p in pictures if p.name.startswith('frame-')]
    if len({p.read_bytes() for p in drawn}) < len(drawn):
        print('NOT READY\n- two frames came out as the same picture; look at the pages')
        return 1
    page_width, page_height, page = sheet_page(data, pictures, width, height)
    with tempfile.TemporaryDirectory() as tmp:
        sheet = pathlib.Path(tmp) / 'sheet.html'
        sheet.write_text(page, encoding='utf-8')
        shoot(browser, sheet, folder / 'sheet.png', page_width, page_height)
    print(f'{folder / "sheet.png"} ({page_width}x{page_height})\nOpen it and look at it before showing it: is the wow moment '
          'in the picture without its caption, is every word readable, is nothing cut?')
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description='One still per direction, on one sheet.')
    commands = parser.add_subparsers(dest='command', required=True)
    init = commands.add_parser('init', help='start a folder')
    init.add_argument('folder')
    init.add_argument('--frame', choices=list(SIZES), default='9:16', help='A is a portrait A-series page')
    init.add_argument('--count', type=int, choices=(2, 3, 4), default=3)
    init.set_defaults(run=cmd_init)
    sheet = commands.add_parser('sheet', help='check, render and lay out')
    sheet.add_argument('folder')
    sheet.add_argument('--browser', help='path of a Chrome or Chromium')
    sheet.set_defaults(run=cmd_sheet)
    args = parser.parse_args(argv)
    try:
        return args.run(args)
    except (InputError, OSError) as error:
        print(f'error: {error}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
