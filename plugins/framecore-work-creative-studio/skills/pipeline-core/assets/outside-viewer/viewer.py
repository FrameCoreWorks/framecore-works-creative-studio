#!/usr/bin/env python3
"""Outside viewer: a finished film seen by somebody who was told nothing (framecore-viewing/1).

  viewer.py look film.mp4 --meant "People see that the shop repairs umbrellas and bring theirs"
        cuts the film into numbered sheets of timed frames in a fresh folder that carries no title and no brief,
        writes the questions there, and prints the one line to give to a fresh agent
  viewer.py report viewing-film.json
        puts what was meant beside what was seen, with the second where the viewer would leave

--meant is written before anybody looks, so nobody bends it afterwards; the viewer's folder does not contain it.
--words lines.srt adds the spoken words, because the viewer sees frames and hears nothing.
Needs ffmpeg with ffprobe and Pillow. No network."""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCHEMA = 'framecore-viewing/1'
FONT = Path(__file__).resolve().parents[1] / 'fonts/inter'
MOST = 96
QUESTIONS = '''You are scrolling on your phone. A video starts. Nobody told you who made it, for whom or why, and nobody will.

Open the sheets in this order, one at a time, and note your honest reaction to each before you open the next one:
{sheets}
Each sheet reads left to right, top to bottom; the number under a frame is its second. The film lasts {seconds} s.
{sound}
Look at nothing else: no other folders, no file names, no web. Do not guess what the author wanted and do not be polite.
You are not reviewing craft and you do not suggest repairs. You are one person with a thumb on the screen, and most videos you leave.

Write {answer} as JSON with exactly these keys, in {language}:
  "first_seconds"  what you thought it was after the first sheet, before the others
  "story"          one sentence: what happens
  "about"          what it is for and who it is for; "I don't know" is a good answer
  "wants"          what it wants you to do or remember; "" when you cannot tell
  "leave"          {{"second": 6.5, "why": "..."}} the first second at which you would scroll on, or null when you would really stay to the end
  "weak"           a list of up to three more {{"second", "why"}} where your attention dropped
  "unclear"        a list of things you did not understand or could not read, with the second
  "seen_before"    what it reminds you of, or ""
  "remember"       the one picture or sentence left tomorrow, or ""
Then answer with one line: done.
'''


class ViewingError(Exception):
    pass


def tool(name):
    found = shutil.which(name)
    if not found:
        raise ViewingError(f'{name} is missing')
    return found


def probe(film):
    done = subprocess.run([tool('ffprobe'), '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(film)], capture_output=True, text=True)
    data = json.loads(done.stdout or '{}') if done.returncode == 0 else {}
    kinds = [s.get('codec_type') for s in data.get('streams', [])]
    seconds = float(data.get('format', {}).get('duration') or 0)
    if 'video' not in kinds or seconds <= 0:
        raise ViewingError(f'{film} is not a film that ffmpeg can read')
    return seconds, 'audio' in kinds


def moments(seconds):
    """The opening is decided in three seconds, so it is seen twice as densely."""
    opening = [i / 4 for i in range(12) if i / 4 < seconds]
    left = max(0.0, seconds - 3)
    step = max(0.5, left / (MOST - 12))
    rest = [3 + i * step for i in range(int(left / step) + 1) if 3 + i * step < seconds - 0.05]
    last = max(0.0, seconds - 0.1)
    return opening, rest + ([last] if not rest or last - rest[-1] > 0.2 else [])


def frame(film, second, height):
    from PIL import Image
    import io
    for back in (0, 0.1, 0.3):
        done = subprocess.run([tool('ffmpeg'), '-v', 'error', '-ss', f'{max(0, second - back):.3f}', '-i', str(film), '-frames:v', '1', '-vf', f'scale=-2:{height}',
                               '-f', 'image2pipe', '-c:v', 'png', '-'], capture_output=True)
        if done.stdout:
            return Image.open(io.BytesIO(done.stdout)).convert('RGB')
    raise ViewingError(f'no frame at {second:.2f} s')


def sheet(pictures, out):
    from PIL import Image, ImageDraw, ImageFont
    files = sorted(FONT.glob('*.ttf')) + sorted(FONT.glob('*.otf'))
    font = ImageFont.truetype(str(files[0]), 24) if files else ImageFont.load_default(24)
    wide, high = pictures[0][1].size
    columns = min(len(pictures), 6 if high > wide else 4 if wide > high * 1.2 else 5)
    rows = -(-len(pictures) // columns)
    board = Image.new('RGB', (columns * (wide + 16) + 16, rows * (high + 52) + 16), (128, 128, 128))
    pen = ImageDraw.Draw(board)
    for number, (second, picture) in enumerate(pictures):
        x, y = 16 + number % columns * (wide + 16), 16 + number // columns * (high + 52)
        board.paste(picture, (x, y))
        pen.text((x, y + high + 8), f'{second:.2f}', fill='white', font=font)
    board.save(out)


def look(film, meant, out=None, words=None, language='the language of the film', record=None):
    film = Path(film).resolve()
    if not film.is_file():
        raise ViewingError(f'no film {film}')
    record = Path(record) if record else Path.cwd() / f'viewing-{film.stem}.json'
    if record.exists():
        raise ViewingError(f'{record} exists; a new version of the film needs a new --record and a new viewer')
    seconds, sound = probe(film)
    if out:
        folder = Path(out)
        if folder.exists() and any(folder.iterdir()):
            raise ViewingError(f'{folder} is not empty')
        folder.mkdir(parents=True, exist_ok=True)
    else:
        folder = Path(tempfile.mkdtemp(prefix='view-'))
    folder = folder.resolve()
    from PIL import Image  # noqa: F401  a clear import error before the slow part
    opening, rest = moments(seconds)
    groups = [opening] + [rest[i:i + 12] for i in range(0, len(rest), 12)]
    sheets = []
    for number, group in enumerate([g for g in groups if g], 1):
        sheets.append(folder / f'{number}.png')
        sheet([(second, frame(film, second, 480)) for second in group], sheets[-1])
    if words:
        (folder / 'words.txt').write_text(Path(words).read_text(encoding='utf-8'), encoding='utf-8')
    heard = ('It has sound, which you cannot hear.' + (' The spoken words are in words.txt; read them after the first sheet.' if words else ' Judge it as most people meet it: muted.')) if sound else 'It has no sound.'
    task = folder / 'task.txt'
    task.write_text(QUESTIONS.format(sheets='\n'.join(f'  {p}' for p in sheets), seconds=f'{seconds:.1f}', sound=heard, answer=folder / 'answer.json', language=language), encoding='utf-8')
    record.write_text(json.dumps({'schema': SCHEMA, 'film': str(film), 'seconds': round(seconds, 2), 'meant': meant.strip(), 'folder': str(folder)}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return record, task, len(sheets)


def spot(item, seconds, name):
    if not isinstance(item, dict) or not isinstance(item.get('second'), (int, float)) or isinstance(item.get('second'), bool) or not str(item.get('why') or '').strip():
        raise ViewingError(f'"{name}" needs a second and a why')
    if not 0 <= item['second'] <= seconds + 0.5:
        raise ViewingError(f'"{name}" names second {item["second"]}, but the film lasts {seconds} s')
    return f'{item["second"]:g} s: {str(item["why"]).strip()}'


def report(record):
    path = Path(record)
    if not path.is_file():
        raise ViewingError(f'no record {path}')
    data = json.loads(path.read_text(encoding='utf-8'))
    if data.get('schema') != SCHEMA:
        raise ViewingError(f'{path} is not a {SCHEMA} record')
    answer = Path(data['folder']) / 'answer.json'
    if not answer.is_file():
        raise ViewingError('the viewer has not answered yet')
    match = re.search(r'\{.*\}', answer.read_text(encoding='utf-8'), re.S)
    try:
        seen = json.loads(match.group(0)) if match else {}
    except ValueError as error:
        raise ViewingError(f'the answer is not JSON: {error}')
    missing = [k for k in ('first_seconds', 'story', 'about', 'wants', 'leave', 'remember') if k not in seen]
    if missing:
        raise ViewingError('the answer lacks ' + ', '.join(missing))
    seconds = data['seconds']
    left = spot(seen['leave'], seconds, 'leave') if seen['leave'] else 'stayed to the end'
    lines = [f'Meant:       {data["meant"] or "(not said)"}', f'Understood:  {seen["story"]} | for: {seen["about"]} | wants: {seen["wants"] or "could not tell"}',
             f'First 3 s:   {seen["first_seconds"]}', f'Would leave: {left}']
    lines += [f'Weak:        {spot(item, seconds, "weak")}' for item in seen.get('weak') or []]
    lines += [f'Unclear:     {item if isinstance(item, str) else json.dumps(item, ensure_ascii=False)}' for item in seen.get('unclear') or []]
    if seen.get('seen_before'):
        lines.append(f'Reminds of:  {seen["seen_before"]}')
    lines += [f'Remembers:   {seen["remember"] or "nothing"}', '',
              'Read it like this: compare Meant with Understood first; a different message is the main fault. Then open the film at the second of leaving',
              'and find the cause in that moment or just before it. Propose at most two changes and leave the rest alone. One viewer is one opinion,',
              'made of still frames without sound: tell the user so, and let them decide.']
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('look')
    p.add_argument('film')
    p.add_argument('--meant', required=True, help='what a viewer should understand and do, in one sentence; "" for a film whose intention nobody knows')
    p.add_argument('--words', help='the spoken words as text or SRT')
    p.add_argument('--language', default='the language of the film', help="the user's language, for the answers")
    p.add_argument('--out', help='an empty folder with a neutral name; a temporary one by default')
    p.add_argument('--record', help='where to keep the record; viewing-<film>.json here by default')
    p = sub.add_parser('report')
    p.add_argument('record')
    args = parser.parse_args(argv)
    try:
        if args.command == 'look':
            record, task, count = look(args.film, args.meant, args.out, args.words, args.language, args.record)
            print(f'{count} sheets. Record: {record}')
            print('Start ONE fresh agent that does not share this conversation (never a fork) and give it only this line, without the film\'s name or a hint:')
            print(f'Read {task} and do exactly what it says.')
            print(f'Then: viewer.py report {record}')
        else:
            print(report(args.record))
    except (ViewingError, OSError, ValueError, KeyError) as error:
        print(f'viewer: {error}', file=sys.stderr)
        return 2
    except ImportError:
        print('viewer: Pillow is missing', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
