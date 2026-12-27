#!/usr/bin/env python3
"""Project passport: one small file that every FrameCore Works plugin reads (framecore-passport/1).

  passport.py init --title "Harbour lights" [--language pl]   create framecore-passport.json here
  passport.py show                                            read it as text
  passport.py --expect-revision 3 set sound.direction dry      edit only the revision you read
  passport.py set look.colors.accent "#d7262b"                write one value (JSON or plain text)
  passport.py decide "Direction 2" --about idea --reason "..." --lock idea   record what the user chose
  passport.py add assets '{"path": "a.jpg", "source": "https://...", "licence": "CC0"}'   append to a list
  passport.py shown "A sign flips when the last bowl sells" "A queue counts down"   append directions already shown
  passport.py look                                            colours for FrameMotion's --look and film plan
  passport.py compare plan.json page.html                     colours and locked words a piece does not follow
  passport.py check                                           structure, colours, contrast, files

Without --file the passport is looked for in this folder and up to four folders above it.
Standard library only, no network. The same file is copied byte for byte into the companions."""
import argparse
import datetime
import html
import json
import os
import re
import sys
from pathlib import Path

SCHEMA = 'framecore-passport/1'
NAME = 'framecore-passport.json'
HEX = re.compile(r'#[0-9a-fA-F]{6}')
PARTS = {'project': dict, 'brief': dict, 'subject': dict, 'idea': dict, 'look': dict, 'sound': dict,
         'copy': list, 'assets': list, 'decisions': list, 'locked': list}
COLORS = ('ground', 'ink', 'accent', 'second')


class PassportError(ValueError):
    pass


def find(start=None):
    here = Path(start or '.').resolve()
    for folder in [here, *list(here.parents)[:4]]:
        if (folder / NAME).is_file():
            return folder / NAME
    return None


def load(path):
    try:
        doc = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        raise PassportError(f'cannot read {path}: {error}')
    if not isinstance(doc, dict) or doc.get('schema') != SCHEMA:
        raise PassportError(f'{path} is not a {SCHEMA} file')
    for part, kind in PARTS.items():
        if part in doc and not isinstance(doc[part], kind):
            raise PassportError(f'"{part}" must be a {"list" if kind is list else "group of fields"}')
    if not isinstance(doc.get('revision', 0), int):
        raise PassportError('"revision" must be a whole number')
    if not all(isinstance(lock, str) for lock in doc.get('locked', [])):
        raise PassportError('"locked" must be a list of field names')
    return doc


def check_revision(doc, expected):
    current = doc.get('revision', 0)
    if current != expected:
        raise PassportError(f'expected revision {expected}, found {current}; read the passport again and reconcile the change')


def save(path, doc, *, create=False):
    """The exclusive staging file serializes revision check and replace across cooperating writers."""
    path = Path(path)
    temporary = path.with_name(f'.{path.name}.writing')
    try:
        handle = open(temporary, 'x', encoding='utf-8', opener=lambda name, flags: os.open(name, flags, 0o644))
    except FileExistsError:
        raise PassportError(f'passport busy ({temporary}); read it again after the other writer finishes') from None
    try:
        with handle:
            revision = doc.get('revision', 0)
            if create:
                if path.exists():
                    raise PassportError(f'this project already has a passport: {path}')
            else:
                check_revision(load(path), revision)
            updated = dict(doc, revision=revision + 1, updated=datetime.date.today().isoformat())
            out = json.dumps(updated, ensure_ascii=False, indent=2)
            handle.write(out + '\n')
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise
    doc.update(updated)


def lock_on(doc, where):
    """The lock that covers a field: a lock on idea covers idea.sentence, and changing look touches a lock on look.colors."""
    for lock in doc.get('locked', []):
        if where == lock or where.startswith(lock + '.') or lock.startswith(where + '.'):
            return lock
    return None


def copy_id_error(rows):
    seen = []
    for row in rows:
        if isinstance(row, dict) and row.get('id') not in (None, ''):
            # A numeric ID and its printed form name the same line at the CLI.
            if row['id'] in seen or any(str(i) == str(row['id']) for i in seen):
                return 'duplicate copy id: ' + str(row['id'])
            seen.append(row['id'])


def guard(doc, where, user_said, new_copy=None):
    lock = lock_on(doc, where)
    if where == 'copy' and new_copy is not None:
        # User approval changes the wording, never which of two rows a reader sees.
        error = copy_id_error(new_copy)
        if error:
            raise PassportError(error)
        # Preserve locked lines even in older passports without IDs.
        remaining = list(new_copy)
        for line in doc.get('copy', []):
            if not isinstance(line, dict) or not line.get('locked'):
                continue
            if line not in remaining:
                lock = 'copy'
                break
            remaining.remove(line)
    if lock and not (user_said or '').strip():
        raise PassportError(f'"{lock}" is locked by the user\'s decision; change it only when the user asks, with --user-said "their words"')
    return lock


def copy_with_text(doc, line_id, text):
    """Address one exact line by ID, never by its position in a list."""
    rows = list(doc.get('copy', []))
    matches = [i for i, row in enumerate(rows) if isinstance(row, dict)
               and row.get('id') is not None and str(row['id']) == line_id]
    if not line_id or len(matches) != 1:
        raise PassportError(f'expected one copy line with id "{line_id}", found {len(matches)}')
    i = matches[0]
    rows[i] = dict(rows[i], text=text)
    return rows


def value_of(text):
    try:
        return json.loads(text)
    except ValueError:
        return text


def put(doc, where, value):
    keys = where.split('.')
    if keys[0] not in PARTS or keys[0] in ('decisions', 'locked'):
        raise PassportError(f'"{keys[0]}" cannot be set; parts: ' + ', '.join(p for p in PARTS if p not in ('decisions', 'locked')))
    if PARTS[keys[0]] is list and len(keys) > 1:
        raise PassportError(f'"{keys[0]}" is a list; use add, or set the whole list')
    if len(keys) == 1 and not isinstance(value, PARTS[keys[0]]):
        raise PassportError(f'"{where}" needs a JSON {"list" if PARTS[keys[0]] is list else "object"}')
    node = doc
    for key in keys[:-1]:
        node = node.setdefault(key, {})
        if not isinstance(node, dict):
            raise PassportError(f'"{where}" goes through a value that is not a group of fields')
    node[keys[-1]] = value


def note(doc, choice, about='', reason='', by='user'):
    doc.setdefault('decisions', []).append({k: v for k, v in {
        'date': datetime.date.today().isoformat(), 'by': by, 'about': about, 'choice': choice, 'reason': reason}.items() if v})


def luminance(color):
    parts = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def palette(doc):
    colors = doc.get('look', {}).get('colors', {})
    return {k: v for k, v in colors.items() if isinstance(v, str)} if isinstance(colors, dict) else {}


def check(doc, base):
    errors, warnings = [], []
    if not doc.get('project', {}).get('title'):
        errors.append('project.title is empty')
    colors = palette(doc)
    for name, color in colors.items():
        if not HEX.fullmatch(color):
            errors.append(f'look.colors.{name} is not #rrggbb: {color}')
    if all(HEX.fullmatch(colors.get(k, '')) for k in ('ground', 'ink')) and contrast(colors['ground'], colors['ink']) < 4.5:
        warnings.append(f'ink on ground has contrast {contrast(colors["ground"], colors["ink"]):.1f}:1, under 4.5:1 for small text')
    error = copy_id_error(doc.get('copy', []))
    if error:
        errors.append(error)
    for n, item in enumerate(doc.get('copy', [])):
        if not isinstance(item, dict) or not isinstance(item.get('text'), str):
            errors.append(f'copy[{n}] needs a "text"')
    for n, item in enumerate(doc.get('assets', [])):
        if not isinstance(item, dict) or not item.get('path'):
            errors.append(f'assets[{n}] needs a "path"')
            continue
        if not (base / str(item['path'])).exists():
            warnings.append(f'assets[{n}] is not on disk: {item["path"]}')
        if not item.get('licence'):
            warnings.append(f'assets[{n}] has no licence: {item["path"]}')
    fonts = doc.get('look', {}).get('fonts', {})
    for name, font in (fonts.items() if isinstance(fonts, dict) else []):
        if isinstance(font, dict) and font.get('file') and not (base / str(font['file'])).exists():
            warnings.append(f'look.fonts.{name} file is not on disk: {font["file"]}')
    for lock in doc.get('locked', []):
        node = doc
        for key in str(lock).split('.'):
            node = node.get(key) if isinstance(node, dict) else None
        if not node:
            errors.append(f'locked field is empty: {lock}')
    return errors, warnings


def colors_in(text):
    text = re.sub(r'\brgb\(\s*(\d{1,3})[\s,]+(\d{1,3})[\s,]+(\d{1,3})\s*\)',
                  lambda m: '#' + ''.join(f'{min(int(c), 255):02x}' for c in m.groups()) + ' ', text)
    found = {m.lower() for m in re.findall(r'#[0-9a-fA-F]{6}(?![0-9a-zA-Z])', text)}
    return found | {'#' + ''.join(c * 2 for c in m[1:]).lower() for m in re.findall(r'#[0-9a-fA-F]{3}(?![0-9a-zA-Z])', text)}


def plain(text):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', text.replace('\\n', ' ')))).strip()


def compare(doc, files):
    """What the pieces use that the passport does not say. A listed colour is a question, not a fault."""
    texts = {f: Path(f).read_text(encoding='utf-8', errors='replace') for f in files}
    own = {c.lower() for c in palette(doc).values()}
    lines = []
    for name, text in texts.items():
        used = colors_in(text)
        if own and used - own:
            lines.append(f'{name}: colours outside the passport: ' + ', '.join(sorted(used - own)))
        if own and re.search(r'\b(?:hsla?|hwb|lab|lch|oklab|oklch|color)\(\s*[\d.]', text):
            lines.append(f'{name}: some colours are written in a form this tool does not read (hsl, oklch and similar); compare them by eye')
        for key in ('ground', 'accent'):
            color = palette(doc).get(key, '').lower()
            if used and color and color not in used:
                lines.append(f'{name}: {key} {color} is not used')
    everything = ' '.join(plain(json.dumps(value_of(t), ensure_ascii=False) if n.endswith('.json') else t) for n, t in texts.items())
    for item in doc.get('copy', []):
        if isinstance(item, dict) and isinstance(item.get('text'), str) and item.get('locked') and plain(item['text']) not in everything:
            lines.append(f'locked words not found: "{item["text"]}"')
    return lines


def show(doc):
    out = [f'{doc.get("project", {}).get("title", "(no title)")}  revision {doc.get("revision", 0)}, {doc.get("updated", "")}']

    def walk(value, depth):
        pad = '  ' * depth
        for key, item in (value.items() if isinstance(value, dict) else enumerate(value, 1)):
            if isinstance(item, dict) and isinstance(value, list):
                out.append(f'{pad}- ' + '; '.join(f'{k}: {v}' for k, v in item.items()))
            elif isinstance(item, (dict, list)):
                out.append(f'{pad}{key}:')
                walk(item, depth + 1)
            else:
                out.append(f'{pad}- {item}' if isinstance(value, list) else f'{pad}{key}: {item}')
    walk({k: doc[k] for k in PARTS if doc.get(k)}, 0)
    return '\n'.join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--file', help=f'the passport (default: {NAME} here or up to four folders above)')
    parser.add_argument('--expect-revision', type=int, help='for set, add or decide, refuse changes since this revision')
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('init')
    p.add_argument('--title', required=True)
    p.add_argument('--language')
    for name in ('show', 'look', 'check'):
        sub.add_parser(name)
    p = sub.add_parser('set')
    p.add_argument('where')
    p.add_argument('value')
    p.add_argument('--user-said')
    p = sub.add_parser('add')
    p.add_argument('where', choices=['copy', 'assets'])
    p.add_argument('value')
    p.add_argument('--user-said')
    p = sub.add_parser('shown', help='append only the new directions shown in this project')
    p.add_argument('ideas', nargs='+', help='one short description per argument')
    p = sub.add_parser('decide')
    p.add_argument('choice')
    p.add_argument('--about', default='')
    p.add_argument('--reason', default='')
    p.add_argument('--by', default='user', help='user, or the plugin that decided a detail itself')
    p.add_argument('--lock', action='append', default=[], help='a field nobody changes again without the user')
    p = sub.add_parser('compare')
    p.add_argument('files', nargs='+')
    args = parser.parse_args(argv)
    if args.expect_revision is not None and args.command not in ('set', 'add', 'decide'):
        parser.error('--expect-revision applies to set, add or decide')
    try:
        if args.command == 'init':
            path = Path(args.file or NAME)
            existing = path if path.exists() else (None if args.file else find())
            if existing:
                raise PassportError(f'this project already has a passport: {existing}')
            doc = {'schema': SCHEMA, 'revision': 0, 'project': {'title': args.title, **({'language': args.language} if args.language else {})}}
            save(path, doc, create=True)
            print(path.resolve())
            return 0
        path = Path(args.file) if args.file else find()
        if not path:
            raise PassportError(f'no {NAME} here or in the folders above; start one with init')
        doc = load(path)
        if args.expect_revision is not None:
            check_revision(doc, args.expect_revision)
        if args.command == 'show':
            print(show(doc))
            if not args.file and path.parent != Path.cwd().resolve():
                relative = Path(os.path.relpath(path, Path.cwd().resolve())).as_posix()
                print(f'Inherited from {relative}. Check this is the same project before using it.')
        elif args.command == 'set':
            line = re.fullmatch(r'copy\.(.+)\.text', args.where)
            where = 'copy' if line else args.where
            value = copy_with_text(doc, line[1], args.value) if line else value_of(args.value)
            lock = guard(doc, where, args.user_said, value if isinstance(value, list) else None)
            put(doc, where, value)
            if lock:
                note(doc, args.user_said, args.where)
            save(path, doc)
        elif args.command == 'add':
            value = value_of(args.value)
            if not isinstance(value, dict):
                raise PassportError('add needs a JSON object')
            lock = guard(doc, args.where, args.user_said, [*doc.get('copy', []), value])
            doc.setdefault(args.where, []).append(value)
            if lock:
                note(doc, args.user_said, args.where)
            save(path, doc)
        elif args.command == 'shown':
            guard(doc, 'project.shown_ideas', None)
            previous = doc.get('project', {}).get('shown_ideas', [])
            if not isinstance(previous, list) or not all(isinstance(line, str) for line in previous):
                raise PassportError('project.shown_ideas must be a list of descriptions')
            lines = [line.strip() for line in args.ideas]
            if not all(lines):
                raise PassportError('give a description for each direction shown')
            # Exact retries are harmless. The author compares meaning before showing the ideas.
            seen = set(previous)
            additions = [line for line in dict.fromkeys(lines) if line not in seen]
            if additions:
                put(doc, 'project.shown_ideas', previous + additions)
                save(path, doc)
        elif args.command == 'decide':
            if args.lock and args.by != 'user':
                raise PassportError('only a decision of the user locks a field')
            note(doc, args.choice, args.about, args.reason, args.by)
            doc['locked'] = doc.get('locked', []) + [x for x in args.lock if x not in doc.get('locked', [])]
            errors = [e for e in check(doc, path.parent)[0] if e.startswith('locked')]
            if errors:
                raise PassportError('; '.join(errors) + ' (set it first)')
            save(path, doc)
        elif args.command == 'look':
            colors = palette(doc)
            missing = [k for k in COLORS[:3] if not HEX.fullmatch(colors.get(k, ''))]
            if missing:
                raise PassportError('look.colors has no ' + ', '.join(missing))
            print(json.dumps({'arg': ','.join(colors[k] for k in COLORS[:3]), 'look': {k: colors[k] for k in COLORS if k in colors}}))
        elif args.command == 'compare':
            lines = compare(doc, args.files)
            print('\n'.join(lines) or 'follows the passport')
            return 1 if lines else 0
        elif args.command == 'check':
            errors, warnings = check(doc, path.parent)
            print('\n'.join([f'ERROR {e}' for e in errors] + [f'WARNING {w}' for w in warnings]) or 'PASS')
            return 1 if errors else 0
    except (PassportError, OSError) as error:
        print(f'passport: {error}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
