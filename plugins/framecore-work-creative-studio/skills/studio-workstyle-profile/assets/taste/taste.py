#!/usr/bin/env python3
"""Taste memory: what one user chose and rejected, kept on their own computer (framecore-taste/1).

  taste.py card --medium film [--brand "Lipa"]                what to use for the next ideas (read this first); a brand's DNA too
  taste.py on --user-said "yes, remember it"                  start remembering, after the user agreed
  taste.py add liked "ends on people, not on the logo" --why "it feels warmer" --about idea --medium film --project spring
  taste.py add rejected "neon city at night" --why "seen it everywhere" --tag neon
  taste.py add rule "no zoom-out in the middle of a shot"     something the user stated for the future
  taste.py add used "a repair ticket becomes the timeline" --brand "Lipa"   an idea already made; not offered again
  taste.py add liked "a city grows inside a phone" --bar --about work --why "a story with a reason" --seen "one unbroken camera move" --picture sheet.png
                                                              a finished piece that amazed the user: the level new work is held to
  taste.py list | remove t3 | off | forget --yes
  taste.py export taste.json [--without-brands]               to carry it to another computer or project
  taste.py import taste.json

The file is ~/.framecore-studio/taste.json, or FRAMECORE_TASTE, or --file. Standard library only, no network."""
import argparse
import datetime
import hashlib
import json
import os
import re
import secrets
import shutil
import stat
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

SCHEMA = 'framecore-taste/1'
VERDICTS = ('rule', 'liked', 'rejected', 'used')
ABOUT = ('idea', 'look', 'movement', 'sound', 'words', 'pace', 'work')
MEDIA = ('any', 'film', 'motion', 'graphic', 'text', 'sound')
LIMIT = 300
SHOWN = 12
PICTURE = re.compile(r'taste-[0-9a-f]{32}(?:\.[a-z0-9]{1,8})?')
PRIVATE = re.compile(r'[\w.+-]+@[\w-]+\.\w+|(?:\d[ \-]?){8,}\d')
NOT_ASKED = ('Taste memory: nothing is kept and the user has not been asked.\n'
             'Give the ideas now. TO DO in your next reply, once the user picks or rejects something: do the work, then end with one question in '
             'their language: "May I remember what you choose and reject, so the next ideas start closer to you? It stays in one file on your '
             'computer, nothing is sent, and you can switch it off or delete it." Then run "on" or "off" with their answer, and "add" what they just chose.')
USE = ('Use it to choose and to skip, not to repeat: the brief, the project passport and the brand come first; keep at least one '
       'direction this card would not predict; never tell the user what they "always" like.')

HOLD = ('Hold every direction beside the bar before showing it: is there an event as strong, and a reason for it, in THIS subject? Name it in one line '
        'per direction ("beside your bar: ..."). A direction with none is reworked or dropped, not shown with an excuse. '
        'The brief still leads: an event that hides the offer or feeds the fear it should calm is below the bar. '
        'Take the level, never the subject, the plot or the look: a copy of the bar is below it. '
        'The level is in the event, the light and the composition, not in render time: a trial frame stays a drawing of minutes, with the usual means and at most two corrections.')


class TasteError(Exception):
    pass


def where(given=None):
    return Path(given or os.environ.get('FRAMECORE_TASTE') or Path.home() / '.framecore-studio/taste.json').expanduser()


def key(text):
    return re.sub(r'[\W_]+', ' ', str(text)).strip().casefold()


def brand_key(text):
    """Brand punctuation can distinguish clients, even when their kit slugs match."""
    return ' '.join(str(text).casefold().split())


def valid(entry):
    if not isinstance(entry, dict) or entry.get('verdict') not in VERDICTS:
        raise TasteError('every note needs a verdict: ' + ', '.join(VERDICTS))
    if not str(entry.get('what') or '').strip():
        raise TasteError('a note needs words')
    if entry.get('about', 'idea') not in ABOUT or entry.get('medium', 'any') not in MEDIA:
        raise TasteError('unknown "about" or "medium" in a note')
    if 'picture' in entry and not isinstance(entry['picture'], str):
        raise TasteError('a picture reference must be text')
    for name, value in entry.items():
        if name == 'picture' and PICTURE.fullmatch(value):
            continue  # generated hex strings can resemble phone numbers
        for text in value if isinstance(value, list) else [value]:
            if not isinstance(text, (str, bool)):
                raise TasteError(f'"{name}" must be text')
            if isinstance(text, str) and len(text) > LIMIT:
                raise TasteError(f'"{name}" is longer than {LIMIT} characters; keep the decision, not the conversation')
            if name not in ('date', 'id') and isinstance(text, str) and PRIVATE.search(text):
                raise TasteError(f'"{name}" looks like an address or a phone number; taste notes hold no contacts')
    return entry


def load(path):
    if path.is_symlink():
        raise TasteError('use the actual taste file, not a symbolic link')
    if not path.exists():
        return None
    if not path.is_file() or path.stat().st_nlink != 1:
        raise TasteError('expected a regular, unshared taste file')
    try:
        doc = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as error:
        raise TasteError(f'cannot read {path}: {error}')
    if not isinstance(doc, dict) or doc.get('schema') != SCHEMA or not isinstance(doc.get('notes'), list):
        raise TasteError(f'{path} is not a {SCHEMA} file')
    if not isinstance(doc.get('_pictures', {}), dict):
        raise TasteError('invalid picture records')
    for entry in doc['notes']:
        valid(entry)
    return doc


def writable_path(path):
    if path.is_symlink():
        raise TasteError('refusing to write through a symbolic link')
    real = path.resolve()
    if any((folder / 'plugin.json').is_file() for folder in real.parents):
        raise TasteError('this folder belongs to a plugin; a user\'s taste is never kept in one')
    return real


def save(path, doc, *, exclusive=False):
    real = writable_path(path)
    doc['updated'] = datetime.date.today().isoformat()
    real.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=real.parent, prefix='.taste-')  # readable by its owner only
    try:
        with os.fdopen(handle, 'w', encoding='utf-8') as out:
            out.write(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')
        if exclusive:
            # Publish the complete export only if the destination is still free.
            os.link(temporary, real)
            Path(temporary).unlink()
        else:
            os.replace(temporary, real)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


def portable(note):
    """Only local adds may attach a picture, even when importing a raw profile."""
    return {k: v for k, v in note.items() if k != 'picture'}


def picture_name(profile, token, suffix):
    """A copied profile or a filename alone cannot claim another profile's picture."""
    data = os.fsencode(profile.resolve()) + b'\0' + (token + suffix).encode('ascii')
    return 'taste-' + hashlib.sha256(data).hexdigest()[:32] + suffix


def identity(info):
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns]


def owned_picture(profile, name, record):
    # A legacy t1.png or a path in a note alone proves nothing. Never take its basename.
    if not isinstance(record, dict) or not PICTURE.fullmatch(name):
        return None
    token = record.get('token')
    if not isinstance(token, str) or not re.fullmatch(r'[0-9a-f]{32}', token):
        return None
    if name != picture_name(profile, token, Path(name).suffix):
        return None
    folder = profile.parent / 'bar'
    picture = folder / name
    try:
        if not stat.S_ISDIR(folder.lstat().st_mode) or folder.resolve() != profile.parent.resolve() / 'bar':
            return None
        info = picture.lstat()
    except FileNotFoundError:
        return None
    if stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and identity(info) == record.get('file'):
        return picture
    return None


def save_with_picture(path, doc, note, source):
    folder = writable_path(path).parent / 'bar'
    folder.mkdir(mode=0o700, exist_ok=True)
    if not stat.S_ISDIR(folder.lstat().st_mode) or folder.resolve() != folder or (folder / 'plugin.json').is_file():
        raise TasteError('unsafe picture folder')
    suffix = source.suffix.lower()
    if not re.fullmatch(r'\.[a-z0-9]{1,8}', suffix):
        suffix = ''
    # Exclusive creation keeps two t1 notes, even in the same directory, independent.
    token = secrets.token_hex(16)
    picture = folder / picture_name(path, token, suffix)
    handle = os.open(picture, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    created = os.fstat(handle)
    try:
        with os.fdopen(handle, 'wb') as out, source.open('rb') as src:
            shutil.copyfileobj(src, out)
        info = picture.lstat()
        if not os.path.samestat(created, info):
            raise TasteError('picture replaced during copy')
        note['picture'] = picture.name
        doc.setdefault('_pictures', {})[picture.name] = {'token': token, 'file': identity(info)}
        save(path, doc)
    except BaseException:
        if picture.exists() and os.path.samestat(created, picture.lstat()):
            picture.unlink()
        raise


def discard(path, doc, keep=None):
    """Commit the requested note change before unlinking any last references."""
    names = {n['picture'] for n in doc['notes'] if n.get('picture')}
    if keep is not None:
        names.difference_update(n.get('picture') for n in keep)
    records = doc.get('_pictures', {})
    retired = {name: records.pop(name, None) for name in names}
    if not records:
        doc.pop('_pictures', None)
    if keep is None:
        writable_path(path).unlink()
    else:
        doc['notes'] = keep
        save(path, doc)
    errors = []
    for name, record in retired.items():
        try:
            picture = owned_picture(path, name, record)
            if picture is None:
                print(f'taste: missing or unverified picture {name!r}, skipped. Check bar/ manually.', file=sys.stderr)
            else:
                picture.unlink()
        except OSError as error:
            errors.append(str(error))
    if errors:
        raise TasteError('notes deleted, picture cleanup incomplete: ' + ', '.join(errors))


def next_id(doc):
    return 't' + str(max([int(n['id'][1:]) for n in doc['notes'] if re.fullmatch(r't\d+', str(n.get('id')))] or [0]) + 1)


def add(doc, entry):
    entry = valid({k: v for k, v in entry.items() if v})
    # A note can only replace another on the same cards. Legacy notes default to all media.
    same = [n for n in doc['notes'] if n.get('medium', 'any') == entry.get('medium', 'any')
            and brand_key(n.get('brand', '')) == brand_key(entry.get('brand', ''))
            and all(key(n.get(k, '')) == key(entry.get(k, '')) for k in ('verdict', 'what', 'project'))]
    if same and entry.get('bar') and not same[0].get('bar'):
        same[0].update({k: v for k, v in entry.items() if k in ('bar', 'seen', 'picture') or not same[0].get(k)})
        return same[0], True
    if same:
        return same[0], False
    entry = {'id': next_id(doc), 'date': datetime.date.today().isoformat(), **{k: v for k, v in entry.items() if k != 'id'}}
    doc['notes'].append(entry)
    return entry, True


def line(note):
    text = f'- "{note["what"]}"'
    if note.get('why'):
        text += f', because "{note["why"]}"'
    if note['verdict'] == 'rejected' and note.get('execution'):
        text += ' (the idea was fine, the execution failed: it may come back well made)'
    elif note['verdict'] in ('liked', 'rejected') and not note.get('why'):
        text += ' (no reason given: this one proposal, not a pattern)'
    details = [note.get('about', ''), note.get('project', ''), note.get('date', '')[:7]]
    return text + ' [' + ', '.join(d for d in details if d) + ']'


def distinct_examples(notes):
    """An example shared by two active scopes uses one slot. Keep distinct reasons and pictures."""
    seen, kept = set(), []
    for n in reversed(notes):
        example = (n['verdict'], line(n), bool(n.get('bar')), str(n.get('seen', '')), n.get('picture'))
        if example not in seen:
            kept.append(n)
            seen.add(example)
    return kept[::-1]


def tags(notes):
    """A tag counts once per project: one evening of corrections is one observation."""
    seen = defaultdict(lambda: {'liked': set(), 'rejected': set()})
    for note in notes:
        if note['verdict'] in ('liked', 'rejected') and not note.get('execution'):
            for tag in note.get('tags', []):
                seen[key(tag)][note['verdict']].add(key(note.get('project', '')) or note.get('date', ''))
    repeated, mixed = [], []
    for tag, sides in sorted(seen.items()):
        yes, no = len(sides['liked']), len(sides['rejected'])
        if yes and no:
            mixed.append(f'- {tag}: chosen in {yes}, rejected in {no}; ask when it decides something')
        elif max(yes, no) > 1:
            repeated.append(f'- {tag}: {"chosen" if yes else "rejected"} in {max(yes, no)} separate projects')
    return repeated, mixed


def bar(notes, path, records, medium='any'):
    """The user's own examples of level; both ends when they gave both."""
    out = []
    for verdict, title in (('liked', 'This level or better:'), ('rejected', 'Below the bar:')):
        for note in [n for n in notes if n.get('bar') and n['verdict'] == verdict][-5:]:
            out += [title] if title not in out else []
            out.append(line(note))
            if note.get('seen'):
                out.append(f'    what carries it, as seen by the agent and not said by the user: {note["seen"]}')
            if note.get('picture'):
                picture = owned_picture(path, note['picture'], records.get(note['picture']))
                out.append(f'    picture, open it: {picture}' if picture else '    its picture is missing or unverified')
    if out:
        advice = ('Read the lines aloud. Honour the reasons behind these choices without copying the wording or rhythm. '
                  'For a set, keep the clearest line and try one that a reader would repeat to a friend. '
                  'What could they say only about this offer? Keep the facts, voice and locked words.'
                  if medium == 'text' else HOLD)
        out = ['THE BAR (finished work that set the level for this user):'] + out + [advice]
    return out


def card(doc, medium='any', brand='', path=Path('taste.json')):
    if doc is None:
        return NOT_ASKED
    if not doc.get('remember'):
        return 'Taste memory is switched off by the user: use nothing, save nothing, do not ask again.'
    own = [n for n in doc['notes'] if not n.get('brand') or brand_key(n['brand']) == brand_key(brand)]
    notes = [n for n in own if medium == 'any' or n.get('medium', 'any') in ('any', medium)]
    if brand:
        # Short lists take their tail. Keep this brand's examples there, newest last.
        # Rules are never shortened and keep their original order.
        notes.sort(key=lambda n: bool(n.get('brand')) and n['verdict'] != 'rule')
    out = [f'Taste card: {len(notes)} notes' + (f' for {medium}' if medium != 'any' else '') + (f', brand {brand}' if brand else '')]
    other_media = len(own) - len(notes)
    repeated, mixed = tags(notes)
    notes = distinct_examples(notes)
    if not notes:
        out.append('Nothing here yet. Work normally and add the next real choice.')
    out += bar(notes, path, doc.get('_pictures', {}), medium)
    rest = [n for n in notes if not n.get('bar')]
    for title, lines in (
            ('Rules the user stated:', [line(n) for n in rest if n['verdict'] == 'rule']),
            ('Chosen:', [line(n) for n in rest if n['verdict'] == 'liked']),
            ('Rejected:', [line(n) for n in rest if n['verdict'] == 'rejected']),
            ('Already made, do not offer again:', [line(n) for n in rest if n['verdict'] == 'used']),
            ('Repeated:', repeated), ('Contradictory:', mixed)):
        if lines:
            hidden = 0 if title.startswith('Rules') else max(0, len(lines) - SHOWN)
            omitted = 'others' if brand else 'older ones'
            out += [title] + lines[hidden:] + ([f'  ({hidden} {omitted}: list)'] if hidden else [])
    if other_media:
        out.append(f'{other_media} notes are about other media.')
    if len(doc['notes']) > len(own):
        out.append(f'{len(doc["notes"]) - len(own)} notes belong to a brand not named here; they do not apply to this work.')
    if notes:
        out.append(USE)
    return '\n'.join(out)


def brand_dna(name):
    """The brand's own card, when this computer has a kit for it; only the path when Studio is not next to this file."""
    root = Path(os.environ.get('BRAND_KIT_ROOT') or Path.home() / '.framecore-studio/brand-kits').expanduser()
    for index in sorted(root.glob('*/index.json')):
        try:
            data = json.loads(index.read_text(encoding='utf-8'))
            last = data['revisions'][-1]
            # The catalog's "brand" is a filesystem slug. Only a display name identifies a client.
            display = last.get('name') or data.get('name')
            if not display or brand_key(name) != brand_key(display):
                continue
            kit = index.parent / last['file']
            title = f'Brand kit of {last.get("name")}, revision {last["rev"]}: {kit}'
        except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError):
            continue
        tool = Path(__file__).resolve().parents[3] / 'marketing/brand-kit/scripts/brandkit.py'
        done = subprocess.run([sys.executable, str(tool), 'card', str(kit)], capture_output=True, text=True, encoding='utf-8') if tool.is_file() else None
        return title + ('\n' + done.stdout.strip() if done and done.returncode == 0 else '\nRead it before the ideas.')
    return f'No brand kit for "{name}" on this computer; look for brand-kit.json in the project.'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--file', help='another place for the file')
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('card')
    p.add_argument('--medium', choices=MEDIA, default='any')
    p.add_argument('--brand', default='')
    p = sub.add_parser('on')
    p.add_argument('--user-said', required=True, help='their own words')
    sub.add_parser('off')
    sub.add_parser('list')
    p = sub.add_parser('add')
    p.add_argument('verdict', choices=VERDICTS)
    p.add_argument('what', help='the proposal or the rule in a few neutral words')
    p.add_argument('--why', default='', help="the user's reason in their words; leave out when they gave none")
    p.add_argument('--about', choices=ABOUT, default='idea')
    p.add_argument('--medium', choices=MEDIA, default='any')
    p.add_argument('--brand', default='', help='only for this brand')
    p.add_argument('--project', default='')
    p.add_argument('--tag', action='append', default=[], help='a trait that may repeat, such as "slow camera"')
    p.add_argument('--execution', action='store_true', help='rejected because it was badly made, not because of the idea')
    p.add_argument('--bar', action='store_true', help='finished work that sets the level: liked = at least this, rejected = not this')
    p.add_argument('--seen', default='', help='with --bar: what carries it, as you see it; never presented as the user\'s words')
    p.add_argument('--picture', default='', help='with --bar: a still or sheet; a copy is kept in the folder bar/ beside the notes')
    p = sub.add_parser('remove')
    p.add_argument('id')
    p = sub.add_parser('forget', allow_abbrev=False)
    p.add_argument('--yes', action='store_true', help='the user asked to delete everything')
    p = sub.add_parser('export')
    p.add_argument('out')
    p.add_argument('--without-brands', action='store_true', help='leave out notes that belong to a brand')
    p = sub.add_parser('import')
    p.add_argument('source')
    args = parser.parse_args(argv)
    path = where(args.file)
    try:
        if args.command == 'forget' and not args.yes:
            raise TasteError('this deletes every note; run it with --yes only when the user asked for it')
        doc = load(path)
        if args.command == 'card':
            print(card(doc, args.medium, args.brand, path))
            if args.brand:
                print('\n' + brand_dna(args.brand))
            return 0
        if args.command in ('on', 'off'):
            doc = doc or {'schema': SCHEMA, 'notes': []}
            doc['remember'] = args.command == 'on'
            if args.command == 'on':
                doc['agreed'] = {'date': datetime.date.today().isoformat(), 'words': args.user_said[:LIMIT]}
            save(path, doc)
            print(f'{"on" if doc["remember"] else "off"}: {path}')
            if doc['remember'] and os.environ.get('CLAUDE_CODE_REMOTE') == 'true' and not (args.file or os.environ.get('FRAMECORE_TASTE')):
                print('This is a cloud computer that will be deleted: keep the file in the user\'s own project folder (--file) or give them an export.')
            return 0
        if doc is None:
            raise TasteError('nothing is kept yet; run "on" after the user agrees')
        if args.command == 'list':
            for note in doc['notes']:
                print(f'{note.get("id", "?")} {note["verdict"]}{" (" + note["brand"] + ")" if note.get("brand") else ""} {line(note)[2:]}')
            print(f'{len(doc["notes"])} notes, {"on" if doc.get("remember") else "off"}: {path}')
        elif args.command == 'forget':
            discard(path, doc)
            print(f'deleted {path}')
        elif args.command == 'remove':
            left = [n for n in doc['notes'] if n.get('id') != args.id]
            if len(left) == len(doc['notes']):
                raise TasteError(f'no note {args.id}')
            if len(left) != len(doc['notes']) - 1:
                raise TasteError(f'ambiguous note id {args.id}')
            discard(path, doc, left)
            print(f'removed {args.id}')
        elif args.command == 'export':
            notes = [portable(n) for n in doc['notes'] if not (args.without_brands and n.get('brand'))]
            out = Path(args.out)
            if out.exists() or out.is_symlink():
                raise TasteError(f'{out} exists')
            exported = {k: v for k, v in doc.items() if k != '_pictures'}
            save(out, {**exported, 'notes': notes}, exclusive=True)
            print(f'{len(notes)} notes: {out.resolve()}')
        elif not doc.get('remember'):
            raise TasteError('the user switched taste memory off; nothing was saved')
        elif args.command == 'add':
            if (args.seen or args.picture) and not args.bar:
                raise TasteError('--seen and --picture belong to --bar')
            if args.bar and args.verdict not in ('liked', 'rejected'):
                raise TasteError('the bar is set by finished work the user liked or rejected')
            if args.picture and not Path(args.picture).expanduser().is_file():
                raise TasteError(f'no picture {args.picture}')
            note, new = add(doc, {'verdict': args.verdict, 'what': args.what.strip(), 'why': args.why.strip(), 'about': args.about, 'medium': args.medium,
                                  'brand': args.brand.strip(), 'project': args.project.strip(), 'tags': args.tag, 'execution': args.execution,
                                  'bar': args.bar, 'seen': args.seen.strip()})
            if new and args.picture:
                save_with_picture(path, doc, note, Path(args.picture).expanduser())
            elif new:
                save(path, doc)
            print(f'{"kept" if new else "already kept"} {note["id"]}')
        elif args.command == 'import':
            other = load(Path(args.source))
            if other is None:
                raise TasteError(f'no file {args.source}')
            count = sum(add_dated(doc, portable(note)) for note in other['notes'])
            save(path, doc)
            print(f'{count} new notes, {len(doc["notes"])} in all')
    except (TasteError, OSError) as error:
        print(f'taste: {error}', file=sys.stderr)
        return 2
    return 0


def add_dated(doc, note):
    kept, new = add(doc, note)
    if new and note.get('date'):
        kept['date'] = note['date']
    return new


if __name__ == '__main__':
    sys.exit(main())
