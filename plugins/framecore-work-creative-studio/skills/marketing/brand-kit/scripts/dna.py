"""Brand DNA: the optional "dna" part of a brand kit, its check, a one-page card, a project passport and a pack to carry."""
import datetime
import importlib.util
import json
import os
import pathlib
import re
import zipfile

SKILLS = pathlib.Path(__file__).resolve().parents[3]
KINDS = ('visual', 'motion', 'sound', 'words')
STATUS = ('approved', 'observed', 'proposed')
TEXT = ('essence', 'audience', 'difference', 'belief', 'movement', 'sound')
LISTS = ('character', 'signatures', 'sounds_like', 'never_sounds_like', 'used', 'decisions')
FIELDS = TEXT + LISTS + ('imagery',)
HEX = re.compile(r'#[0-9A-Fa-f]{6}')
OPEN_FONT = re.compile(r'\b(OFL|SIL|Apache|MIT|CC0|public domain)\b', re.I)
# Words every competitor also uses about itself: a character made only of these describes nobody.
EMPTY = re.compile(r'^(modern|professional|innovative|high[- ]quality|quality|unique|friendly|dynamic|premium|'
                   r'nowoczesn\w+|profesjonaln\w+|innowacyjn\w+|wysokiej jakości|jakość|wyjątkow\w+|przyjazn\w+|dynamiczn\w+)$', re.I)
LABELS = {
    'en': {'title': 'brand DNA', 'essence': 'In one sentence', 'audience': 'For whom', 'difference': 'Only this brand can say',
           'belief': 'What it stands for', 'character': 'Character', 'signatures': 'Recognised without the logo by', 'colours': 'Colours',
           'fonts': 'Fonts', 'show': 'Pictures show', 'light': 'Light', 'avoid': 'Pictures avoid', 'movement': 'Movement', 'sound': 'Sound',
           'address': 'Form of address', 'spelling': 'Name', 'sounds_like': 'Sounds like this brand', 'never_sounds_like': 'Never sounds like this',
           'do_not': 'Never', 'claims': 'Claims it may use', 'banned': 'Claims it must not use', 'legal': 'Required lines',
           'used': 'Ideas already made (do not repeat)', 'decisions': 'Decisions', 'source': 'source', 'open': 'not confirmed'},
    'pl': {'title': 'DNA marki', 'essence': 'W jednym zdaniu', 'audience': 'Dla kogo', 'difference': 'Tylko ta marka może powiedzieć',
           'belief': 'W co wierzy', 'character': 'Charakter', 'signatures': 'Rozpoznasz ją bez logo po', 'colours': 'Kolory',
           'fonts': 'Kroje pisma', 'show': 'Zdjęcia pokazują', 'light': 'Światło', 'avoid': 'Na zdjęciach unika', 'movement': 'Ruch', 'sound': 'Dźwięk',
           'address': 'Forma zwracania się', 'spelling': 'Nazwa', 'sounds_like': 'Tak brzmi ta marka', 'never_sounds_like': 'Tak nigdy nie brzmi',
           'do_not': 'Nigdy', 'claims': 'Co wolno obiecać', 'banned': 'Czego nie wolno obiecać', 'legal': 'Wymagane informacje',
           'used': 'Zrobione pomysły (nie powtarzać)', 'decisions': 'Decyzje', 'source': 'źródło', 'open': 'niepotwierdzone',
           'primary': 'główny', 'accent': 'akcent', 'text': 'tekst', 'background': 'tło', 'headline': 'nagłówki', 'body': 'tekst ciągły'},
}


def _module(relative, name):
    path = SKILLS / relative
    if not path.is_file():
        raise ValueError(f'{path} is missing; reinstall Creative Studio')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def real(value):
    """The value without empty strings, "Unknown" and {template placeholders}."""
    if isinstance(value, dict):
        return {k: v for k, v in ((k, real(v)) for k, v in value.items()) if v not in (None, '', [], {})}
    if isinstance(value, list):
        return [v for v in (real(v) for v in value) if v not in (None, '', [], {})]
    if isinstance(value, str):
        value = value.strip()
        return '' if value.lower() in ('unknown', 'nieznane') or re.search(r'\{[^{}]*\}', value) else value
    return value


def dna_of(kit):
    """The filled dna part, without entries whose main words are missing."""
    out = real(kit.get('dna') or {})
    for name, word in (('signatures', 'what'), ('used', 'idea'), ('decisions', 'choice')):
        if name in out:
            out[name] = [item for item in out[name] if item.get(word)]
    return {k: v for k, v in out.items() if v}


def shape(kit):
    """Stop on a damaged file instead of guessing."""
    if not isinstance(kit, dict) or not isinstance(kit.get('name'), str):
        raise ValueError('a brand kit is a JSON object with a name')
    for part in ('colours', 'fonts', 'logo', 'voice', 'claims', 'dna'):
        if not isinstance(kit.get(part, {}), dict):
            raise ValueError(f'"{part}" must be a group of fields')
    dna = kit.get('dna', {})
    for name in TEXT:
        if not isinstance(dna.get(name, ''), str):
            raise ValueError(f'dna.{name} must be text')
    for name in LISTS:
        if not isinstance(dna.get(name, []), list):
            raise ValueError(f'dna.{name} must be a list')
    for name, keys in (('signatures', ('what',)), ('used', ('idea',)), ('decisions', ('choice',))):
        for item in dna.get(name, []):
            if not isinstance(item, dict) or any(not isinstance(item.get(k), str) for k in keys):
                raise ValueError(f'dna.{name}: every entry needs "{keys[0]}"')
    for name in ('imagery', 'status'):
        if not isinstance(dna.get(name, {}), dict):
            raise ValueError(f'dna.{name} must be a group of fields')
    return kit


def colours(kit):
    out = {}
    for name, entry in (kit.get('colours') or {}).items():
        value = entry.get('hex') if isinstance(entry, dict) else entry
        if isinstance(value, str) and HEX.fullmatch(value):
            out[name] = value.lower()
    return out


def unconfirmed(kit):
    dna = dna_of(kit)
    status = (kit.get('dna') or {}).get('status') or {}
    return [f for f in FIELDS if f in dna and f not in ('used', 'decisions') and status.get(f, 'proposed') != 'approved']


def check(kit, base):
    """(errors, gaps, open): what is broken, what is missing and what the user has not confirmed."""
    shape(kit)
    errors, gaps = [], []
    dna, palette = dna_of(kit), colours(kit)
    if not real(kit['name']):
        errors.append('the brand has no name')
    for name, entry in (kit.get('colours') or {}).items():
        value = entry.get('hex') if isinstance(entry, dict) else entry
        if real(value) and name not in palette:
            errors.append(f'colour {name} is not #RRGGBB: {value}')
    for name in ('background', 'text', 'accent'):
        if name not in palette:
            gaps.append(f'colour {name}')
    if 'background' in palette and 'text' in palette:
        ratio = _module('pipeline-core/assets/passport/passport.py', 'studio_passport').contrast(palette['background'], palette['text'])
        if ratio < 4.5:
            errors.append(f'text on background has contrast {ratio:.1f}:1, under 4.5:1')
    for role in ('headline', 'body'):
        entry = (kit.get('fonts') or {}).get(role)
        if not real(entry.get('font') if isinstance(entry, dict) else entry):
            gaps.append(f'font {role}')
    for where, name in files(kit):
        if not (base / name).is_file():
            errors.append(f'{where} is not on disk: {name}')
    if not real((kit.get('logo') or {}).get('files') or {}):
        gaps.append('logo files')
    for name in ('essence', 'audience', 'difference', 'character', 'signatures', 'imagery', 'movement', 'sound', 'sounds_like', 'never_sounds_like'):
        if name not in dna:
            gaps.append(f'dna.{name}')
    traits = [str(t) for t in dna.get('character', [])]
    if traits and all(EMPTY.match(t.strip(' .')) for t in traits):
        gaps.append('dna.character uses only words any competitor uses; add what each trait is not ("calm, never sleepy")')
    for item in dna.get('signatures', []):
        if item.get('kind') not in KINDS:
            errors.append(f'dna.signatures "{item.get("what", "")}": kind is one of {", ".join(KINDS)}')
    for name, value in ((kit.get('dna') or {}).get('status') or {}).items():
        if name not in FIELDS or value not in STATUS:
            errors.append(f'dna.status.{name}: use a dna field with {", ".join(STATUS)}')
    return errors, gaps, unconfirmed(kit)


def files(kit):
    out = [(f'logo {key}', name) for key, name in (real((kit.get('logo') or {}).get('files') or {})).items()]
    return out + [(f'font {role}', f['file']) for role, f in (kit.get('fonts') or {}).items() if isinstance(f, dict) and real(f.get('file'))]


def card(kit, language='en'):
    """One page a person or any other tool can read; missing values are left out, never invented."""
    shape(kit)
    L, k, open_ = LABELS[language], real(kit), unconfirmed(kit)
    dna, voice, claims = dna_of(kit), k.get('voice', {}), k.get('claims', {})
    out = [f'# {k.get("name", "")}: {L["title"]}', '']

    def one(label, value, field=''):
        if value:
            text = '; '.join(map(str, value)) if isinstance(value, list) else value
            out.append(f'- **{L[label]}{" (" + L["open"] + ")" if field in open_ else ""}:** {text}')

    def many(label, items, field=''):
        if items:
            out.extend(['', f'**{L[label]}{" (" + L["open"] + ")" if field in open_ else ""}**', ''] + [f'- {i}' for i in items])

    one('spelling', k.get('spelling'))
    for name in ('essence', 'audience', 'difference', 'belief', 'character'):
        one(name, dna.get(name), name)
    one('colours', [f'{L.get(n, n)} {v}' + (f' ({r})' if (r := (k['colours'][n].get('role') if isinstance(k['colours'][n], dict) else '')) else '')
                    for n, v in colours(k).items()])
    one('fonts', [f'{L.get(role, role)}: {f.get("font") if isinstance(f, dict) else f}' for role, f in k.get('fonts', {}).items()])
    for name in ('show', 'light', 'avoid'):
        one(name, dna.get('imagery', {}).get(name), 'imagery')
    one('movement', dna.get('movement'), 'movement')
    one('sound', dna.get('sound'), 'sound')
    one('address', voice.get('address'))
    many('signatures', [s['what'] for s in dna.get('signatures', [])], 'signatures')
    many('sounds_like', dna.get('sounds_like'), 'sounds_like')
    many('never_sounds_like', dna.get('never_sounds_like'), 'never_sounds_like')
    many('do_not', k.get('do_not'))
    many('claims', [f'{c["text"]} ({L["source"]}: {c.get("source", "?")})' if isinstance(c, dict) else c
                    for c in claims.get('approved', []) if not isinstance(c, dict) or c.get('text')])
    many('banned', claims.get('banned'))
    many('legal', k.get('legal_lines'))
    many('used', [' '.join(filter(None, [u['idea'], f'({", ".join(filter(None, [u.get("where"), u.get("date")]))})' if u.get('where') or u.get('date') else '']))
                  for u in dna.get('used', [])])
    many('decisions', [f'{d["choice"]}' + (f', {d["reason"]}' if d.get('reason') else '') for d in dna.get('decisions', [])])
    return '\n'.join(out) + '\n'


def guide_rows(kit, language='en'):
    """(label, text or list, is a list) for the brand guide; ideas already made and decisions stay internal."""
    shape(kit)
    L, dna, open_ = LABELS[language], dna_of(kit), unconfirmed(kit)
    rows = [(name, name, dna.get(name)) for name in ('essence', 'audience', 'difference', 'belief')]
    rows += [('character', 'character', dna.get('character')), ('signatures', 'signatures', [s['what'] for s in dna.get('signatures', [])])]
    rows += [(name, 'imagery', dna.get('imagery', {}).get(name)) for name in ('show', 'light', 'avoid')]
    rows += [(name, name, dna.get(name)) for name in ('movement', 'sound', 'sounds_like', 'never_sounds_like')]
    return [(L[label] + (f' ({L["open"]})' if field in open_ else ''), value, isinstance(value, list)) for label, field, value in rows if value]


def _font(entry):
    entry = entry if isinstance(entry, dict) else {'font': entry}
    name, weights = str(entry.get('font', '')), {'thin': 100, 'light': 300, 'regular': 400, 'medium': 500, 'semibold': 600, 'bold': 700, 'extrabold': 800, 'black': 900}
    match = re.fullmatch(r'(.+?)\s+(Thin|Light|Regular|Medium|SemiBold|Bold|ExtraBold|Black)', name, re.I)
    return {'family': match[1], 'weight': weights[match[2].lower()]} if match else {'family': name}


def to_passport(kit, kit_path, target, title='', language=''):
    """Start a project passport from the brand, or fill the empty fields of an existing one. Returns (path, filled, kept, left out)."""
    shape(kit)
    passport = _module('pipeline-core/assets/passport/passport.py', 'studio_passport')
    target = pathlib.Path(target)
    k, skipped = real(kit), [f for f in unconfirmed(kit) if (kit['dna'].get('status') or {}).get(f) != 'observed']
    dna = {f: v for f, v in dna_of(kit).items() if f not in skipped}
    palette, base = colours(k), pathlib.Path(kit_path).resolve().parent
    accent = palette.get('accent') or palette.get('primary')
    look = {'ground': palette.get('background'), 'ink': palette.get('text'), 'accent': accent,
            'second': palette.get('primary') if palette.get('primary') != accent else None}

    def relative(path):
        try:
            return pathlib.PurePath(os.path.relpath(path, target.resolve().parent)).as_posix()
        except ValueError:  # another drive on Windows
            return str(path)
    values = {'brief.brand_kit': relative(pathlib.Path(kit_path).resolve())}
    values.update({f'look.colors.{name}': value for name, value in look.items()})
    for role, name in (('headline', 'display'), ('body', 'text')):
        entry = k.get('fonts', {}).get(role)
        if entry:
            values[f'look.fonts.{name}'] = {**_font(entry), **({'file': relative(base / entry['file'])} if isinstance(entry, dict) and entry.get('file') else {})}
    seen = [s['what'] for s in dna.get('signatures', []) if s.get('kind') in ('visual', 'motion')]
    heard = [s['what'] for s in dna.get('signatures', []) if s.get('kind') == 'sound']
    values.update({'look.movement': dna.get('movement'), 'look.light': dna.get('imagery', {}).get('light'), 'look.repeats': '; '.join(seen),
                   'look.never': k.get('do_not', []) + [a for a in [dna.get('imagery', {}).get('avoid')] if a],
                   'sound.direction': '; '.join(filter(None, [dna.get('sound')] + heard)),
                   'subject.name': k.get('name'), 'subject.already_used': [u['idea'] for u in dna.get('used', [])],
                   'subject.portrait': [{'line': dna[f], 'source': f'brand kit, {f}'} for f in ('essence', 'audience', 'difference', 'belief') if f in dna]})
    create = not target.exists()
    if not create:
        doc = passport.load(target)
    else:
        doc = {'schema': passport.SCHEMA, 'revision': 0, 'project': {'title': title or k.get('name', ''), **({'language': language} if language else {})}}
    filled, kept = [], []
    for where, value in values.items():
        if value in (None, '', [], {}):
            continue
        node = doc
        for part in where.split('.'):
            node = node.get(part) if isinstance(node, dict) else None
        if node in (None, '', [], {}):
            if passport.lock_on(doc, where):
                kept.append(where)
                continue
            passport.put(doc, where, value)
            filled.append(where)
        elif node != value:
            kept.append(where)
    if filled:
        passport.save(target, doc, create=create)
    return target, filled, kept, skipped


def learn(kit, used='', where='', decision='', reason=''):
    """Add an idea that was made, or a decision of the client, to the brand's own memory."""
    shape(kit)
    if not used and not decision:
        raise ValueError('give --used or --decision')
    dna, today = kit.setdefault('dna', {}), datetime.date.today().isoformat()
    if used:
        dna.setdefault('used', []).append({k: v for k, v in {'idea': used, 'where': where, 'date': today}.items() if v})
    if decision:
        dna.setdefault('decisions', []).append({k: v for k, v in {'date': today, 'choice': decision, 'reason': reason}.items() if v})
    return kit


def pack(kit, kit_path, out, language='en', notes=True):
    """One ZIP: the kit, a readable card, DESIGN.md, tokens.css, the logo files and the fonts whose licence allows sharing."""
    shape(kit)
    base, out = pathlib.Path(kit_path).resolve().parent, pathlib.Path(out)
    kit, left_out, inside = json.loads(json.dumps(kit)), [], {}
    if not notes:
        for name in ('used', 'decisions'):
            (kit.get('dna') or {}).pop(name, None)

    def take(folder, key, name):
        source = base / name
        if not source.is_file():
            left_out.append(f'{name}: not on disk')
            return None
        inside[f'{folder}/{key}-{source.name}'] = source
        return f'{folder}/{key}-{source.name}'
    logos = (kit.get('logo') or {}).get('files') or {}
    for key in real(logos):
        logos[key] = take('logo', key, logos[key]) or logos[key]
    for role, font in (kit.get('fonts') or {}).items():
        if isinstance(font, dict) and real(font.get('file')):
            if OPEN_FONT.search(str(font.get('licence', ''))):
                font['file'] = take('fonts', role, font['file']) or font['file']
            else:
                left_out.append(f'{font["file"]}: the licence "{font.get("licence") or "not stated"}" does not say it may be shared')
    design, tokens, _ = _module('pipeline-core/assets/design-md/design_md.py', 'studio_design_md').export(kit)
    with zipfile.ZipFile(out, 'x', zipfile.ZIP_DEFLATED) as archive:
        archive.writestr('brand-kit.json', json.dumps(kit, ensure_ascii=False, indent=2) + '\n')
        archive.writestr('BRAND-DNA.md', card(kit, language))
        archive.writestr('DESIGN.md', design)
        archive.writestr('tokens.css', tokens)
        for name, source in inside.items():
            archive.write(source, name)
    return ['brand-kit.json', 'BRAND-DNA.md', 'DESIGN.md', 'tokens.css', *inside], left_out
