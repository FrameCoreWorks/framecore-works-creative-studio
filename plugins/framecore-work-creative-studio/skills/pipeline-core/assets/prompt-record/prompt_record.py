#!/usr/bin/env python3
"""Studio prompt records: one structured planning record per image or video, checked and compiled per generator.

  python3 prompt_record.py check record.json              findings: errors (exit 1) and warnings
  python3 prompt_record.py compile record.json --to ideogram|flux2|prose        an image record
  python3 prompt_record.py compile record.json --to kling3|timestamps|prose   a video record
  python3 prompt_record.py example image|video            a filled example record

Exports include Ideogram prompt JSON, the FLUX.2 template, the Kling 3.0 text-to-video
request and ordered prose. See README.md for surfaces and limits. Standard library only.
Nothing is sent anywhere.
Exit codes: 0 done, 1 the record has errors, 2 bad input.
"""
import argparse
from decimal import Decimal
import json
import math
import re
import sys

SETTING_WORDS = re.compile(r'\b(\d{1,2}\s*:\s*\d{1,2}\b|aspect ratio|\d+\s*(s|sec|seconds|sekund)\b|seed\b|1080p|4k\b|720p)', re.I)
NEGATIVE_WORDS = re.compile(r"\b(no|not|don't|do not|never|without|bez|nie)\b", re.I)
HEX = re.compile(r'^#[0-9a-fA-F]{6}$')


class RecordError(Exception):
    pass


def load(path):
    try:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        raise RecordError(f'{path}: {e}')
    if not isinstance(data, dict) or data.get('kind') not in ('image', 'video'):
        raise RecordError(f'{path}: a record needs "kind": "image" or "video"')
    return data


def text_of(value):
    if isinstance(value, dict):
        return ', '.join(t for t in (text_of(v) for v in value.values()) if t)
    if isinstance(value, list):
        return ', '.join(t for t in (text_of(v) for v in value) if t)
    return str(value) if value is not None else ''


def has_words(value):
    items = value if isinstance(value, list) else [value]
    return bool(items) and all(isinstance(item, str) and item.strip() for item in items)


def input_label(ref, number, image):
    """Only stills have a generic, one-based fallback. Explicit host labels keep their spelling."""
    if image and 'label' not in ref:
        index = ref.get('index', number)
        return f'Image {index}' if re.fullmatch('[1-9][0-9]*', str(index)) else ''
    label = ref.get('label')
    return label.strip() if isinstance(label, str) else ''


def check_references(refs, image=False):
    errors = []
    labels = set()
    for i, ref in enumerate(refs):
        if not isinstance(ref, dict) or not has_words(ref.get('role')):
            errors.append(f'references[{i}] needs a role, for example product or finish')
            continue
        label = input_label(ref, i + 1, image)
        if not label:
            errors.append(f'references[{i}] needs a target label' + (' or positive index' if image else ''))
        elif label in labels:
            errors.append(f'references[{i}] repeats {label}: use one label per input and combine its roles')
        labels.add(label)
    return errors


def check_image(r, model):
    errors, warnings = [], []
    for key in ('subjects', 'text', 'references', 'color_palette'):
        if r.get(key) is not None and not isinstance(r[key], list):
            return [f'{key} must be a list'], warnings
    if not str(r.get('summary', '')).strip():
        errors.append('summary is required: one sentence with subject, action, setting and medium')
    for i, t in enumerate(r.get('text') or []):
        if not isinstance(t, dict) or not str(t.get('text', '')).strip():
            errors.append(f'text[{i}] needs the exact string in "text"')
    if SETTING_WORDS.search(text_of({k: r.get(k) for k in ('summary', 'subjects', 'composition', 'style')})):
        warnings.append('size, aspect ratio, duration or seed appear in the prose fields: put them in params')
    palette = r.get('color_palette') or []
    if isinstance(palette, list) and len(palette) > 16:
        errors.append(f'{len(palette)} colours: Ideogram takes at most 16, Recraft at most 10')
    style = r.get('style') or {}
    if isinstance(style, dict) and style.get('photo') and style.get('art_style'):
        errors.append('style has both photo and art_style: choose one (Ideogram accepts only one)')
    for i, s in enumerate((r.get('subjects') or []) + (r.get('text') or [])):
        box = s.get('bbox') if isinstance(s, dict) else None
        if box is not None and not (isinstance(box, list) and len(box) == 4 and all(isinstance(v, (int, float)) and 0 <= v <= 1000 for v in box) and box[0] < box[2] and box[1] < box[3]):
            errors.append(f'element {i}: bbox must be [y_min, x_min, y_max, x_max] on a 0 to 1000 scale')
    if r.get('avoid') and model == 'flux2':
        warnings.append('FLUX.2 has no negative prompt: describe the wanted result instead of the avoid list')
    elif r.get('avoid'):
        warnings.append('avoid stays out of the image prompt: rephrase or use a verified exclusion field')
    errors.extend(check_references(r.get('references') or [], image=True))
    edit = r.get('edit')
    if edit is not None and not (isinstance(edit, dict) and has_words(edit.get('change'))):
        errors.append('edit needs "change": the target and what changes')
    elif edit and len(text_of(edit.get('preserve'))) > 300:
        warnings.append('the preserve text is long: a detailed description of what must stay tends to make it drift; keep a short blanket clause')
    return errors, warnings


def seconds(value):
    return type(value) is int or (type(value) is float and math.isfinite(value))


def check_video(r, model):
    errors, warnings = [], []
    settings = r.get('settings', {})
    if not isinstance(settings, dict):
        return ['settings must be an object'], warnings
    for key in ('shots', 'subjects', 'references'):
        items = r.get(key)
        if items is not None and (not isinstance(items, list) or not all(isinstance(s, dict) for s in items)):
            return [f'{key} must be a list of objects'], warnings
    shots = r.get('shots') or []
    duration = settings.get('duration_s')
    if not shots:
        errors.append('shots[] is empty: at least one shot is needed')
    errors.extend(check_references(r.get('references') or []))
    ids = set()
    for subject in r.get('subjects') or []:
        name = subject.get('id')
        if not isinstance(name, str) or not name.strip() or name in ids:
            errors.append('each subject needs a unique non-empty string id')
        else:
            ids.add(name)
    t = 0
    for i, s in enumerate(shots):
        start, end = s.get('start_s'), s.get('end_s')
        if not seconds(start) or not seconds(end) or start < 0 or end <= start:
            errors.append(f'shot {i + 1}: start_s and end_s must be finite, nonnegative and in order')
            continue
        if abs(start - t) > 1e-6:
            errors.append(f'shot {i + 1} starts at {start} s, the previous ends at {t} s: shots must touch without gaps or overlaps')
        t = end
        if isinstance(s.get('camera_move'), list) and len(s['camera_move']) > 1:
            warnings.append(f'shot {i + 1}: {len(s["camera_move"])} camera moves; one per shot reads better')
        beats = s.get('beats')
        if beats is not None and beats != [] and not has_words(beats):
            errors.append(f'shot {i + 1}: write beats as ordered text cues, including any intended time ranges')
        dialogue = s.get('dialogue') if s.get('dialogue') is not None else []
        if not isinstance(dialogue, list) or not all(isinstance(d, dict) and isinstance(d.get('line'), str)
                                                    and d['line'].strip() for d in dialogue):
            errors.append(f'shot {i + 1}: dialogue needs a list of speakers with a line each')
            continue
        if not dialogue and not any(has_words(s.get(key)) for key in ('framing', 'action', 'beats', 'camera_move', 'sfx')):
            errors.append(f'shot {i + 1}: describe what we see or hear, even for a hold')
        for d in dialogue:
            if not isinstance(d.get('speaker'), str) or d['speaker'] not in ids:
                errors.append(f'shot {i + 1}: speaker {d.get("speaker")!r} is not in subjects[]')
        words = sum(len(d['line'].split()) for d in dialogue)
        if words and words > 3 * (end - start):
            warnings.append(f'shot {i + 1}: {words} spoken words in {end - start:g} s is likely too long to sync; shorten or split the shot')
        if NEGATIVE_WORDS.search(text_of([s.get('action'), s.get('beats')])) and model in ('veo', 'runway', 'seedance', 'timestamps', 'sora'):
            warnings.append(f'shot {i + 1}: negative wording in the action; describe what happens instead')
    if duration is None:
        warnings.append('settings.duration_s is missing: duration is a generator setting, not prose')
    elif not seconds(duration) or duration <= 0:
        errors.append('settings.duration_s must be a positive finite number')
    elif shots and abs(t - duration) > 1e-6:
        errors.append(f'shots end at {t:g} s but settings.duration_s is {duration:g} s')
    if r.get('on_screen_text'):
        warnings.append('on_screen_text stays out of the prompt: composite the exact copy after generation')
    if r.get('avoid'):
        warnings.append('avoid stays out of the prompt: rephrase or use the target’s separate negative field')
    if SETTING_WORDS.search(text_of([r.get('summary'), [s.get('action') for s in shots]])):
        warnings.append('duration, size or aspect ratio appear in the prose: set them in settings')
    if model in ('kling', 'kling3') and len(shots) > 6:
        errors.append(f'{len(shots)} shots: Kling custom multi-shot takes at most 6')
    if model in ('kling', 'kling3') and not errors:
        total = duration if duration is not None else t
        for i, s in enumerate(shots):
            if s['end_s'] - s['start_s'] < 1:
                errors.append(f'shot {i + 1}: Kling shots last at least 1 s')
            if s['start_s'] % 1 or s['end_s'] % 1:
                errors.append(f'shot {i + 1}: use whole seconds for this export or choose timestamps to preserve the cut')
        if not 3 <= total <= 15 or total % 1:
            errors.append(f'duration {total:g} s: Kling 3.0 takes 3 to 15 s in whole seconds')
    return errors, warnings


def check(r, model=None):
    if r.get('target') is not None and not isinstance(r['target'], dict):
        return ['target must be an object'], []
    model = model or (r.get('target') or {}).get('model')
    if r['kind'] == 'image':
        return check_image(r, model)
    errors, warnings = check_video(r, model)
    if model == 'kling3' and not errors:
        _, errors, notes = kling3_request(r)
        warnings.extend(notes)
    return errors, warnings


def subject_phrase(s):
    parts = [s.get('count') and f"{s['count']}x", s.get('description'), s.get('action') or s.get('pose'),
             s.get('expression'), s.get('clothing') and f"wearing {s['clothing']}", s.get('position') and f"at {s['position']}"]
    return ', '.join(str(p) for p in parts if p)


def compile_ideogram(r):
    style = r.get('style') or {}
    camera = r.get('camera') or {}
    sd = {k: v for k, v in {'aesthetics': style.get('mood'), 'lighting': text_of(r.get('lighting')) or None,
                            'photo': style.get('photo') or (text_of(camera) or None if not style.get('art_style') else None),
                            'art_style': style.get('art_style'), 'medium': style.get('medium'),
                            'color_palette': [c for c in (r.get('color_palette') or []) if HEX.match(str(c))] or None}.items() if v}
    elements = []
    for s in r.get('subjects') or []:
        e = {'type': 'obj', 'desc': subject_phrase(s)}
        if s.get('bbox'):
            e['bbox'] = s['bbox']
        elements.append(e)
    for t in r.get('text') or []:
        e = {'type': 'text', 'text': t['text'], 'desc': ', '.join(str(t[k]) for k in ('font', 'size', 'color', 'location') if t.get(k)) or 'text'}
        if t.get('bbox'):
            e['bbox'] = t['bbox']
        elements.append(e)
    out = {'high_level_description': r['summary']}
    if sd:
        out['style_description'] = sd
    out['compositional_deconstruction'] = {'background': text_of(r.get('background')) or 'plain background', 'elements': elements}
    return json.dumps(out, ensure_ascii=False, indent=2)


def compile_flux2(r):
    camera = r.get('camera') or {}
    out = {'scene': r['summary'],
           'subjects': [{k: v for k, v in {'description': s.get('description'), 'position': s.get('position'), 'action': s.get('action') or s.get('pose')}.items() if v} for s in r.get('subjects') or []],
           'style': text_of({k: v for k, v in (r.get('style') or {}).items() if k != 'mood'}) or None,
           'color_palette': r.get('color_palette') or None,
           'lighting': text_of(r.get('lighting')) or None,
           'mood': (r.get('style') or {}).get('mood'),
           'background': text_of(r.get('background')) or None,
           'composition': text_of(r.get('composition')) or None,
           'camera': {k: camera[k] for k in ('angle', 'lens', 'depth_of_field') if camera.get(k)} or None}
    out = {k: v for k, v in out.items() if v}
    texts = [f'the text "{t["text"]}"' + (f' in {t["font"]}' if t.get('font') else '') + (f', {t["color"]}' if t.get('color') else '') + (f', {t["location"]}' if t.get('location') else '') for t in r.get('text') or []]
    if texts:
        out['text'] = '; '.join(texts)
    return json.dumps(out, ensure_ascii=False, indent=2)


def compile_image_prose(r):
    """Ordered prose (narrative card): summary, purpose, subjects, setting, composition and camera, light, style, exact text, constraints."""
    lines = [r['summary'].rstrip('.') + '.']
    if r.get('use_context'):
        lines.append(f'For {text_of(r["use_context"])}.')
    lines += [subject_phrase(s).capitalize() + '.' for s in r.get('subjects') or []]
    for k in ('background', 'composition', 'camera', 'lighting', 'style'):
        if r.get(k):
            lines.append(f'{k.capitalize()}: {text_of(r[k])}.')
    if r.get('color_palette'):
        lines.append('Colours: ' + ', '.join(map(str, r['color_palette'])) + '.')
    for t in r.get('text') or []:
        lines.append(f'The text "{t["text"]}"' + ''.join(f', {t[k]}' for k in ('font', 'size', 'color', 'location') if t.get(k)) + ', spelled exactly.')
    edit = r.get('edit') or {}
    if edit.get('change'):
        lines.append(f'Change: {edit["change"]}. ' + (f'Keep {edit["preserve"]}.' if edit.get('preserve') else 'Keep everything else unchanged.'))
    return '\n'.join(lines)


def ts(seconds):
    minutes, whole = divmod(int(seconds), 60)
    fraction = format(Decimal(str(seconds)), 'f').partition('.')[2].rstrip('0')
    return f'{minutes:02d}:{whole:02d}' + ('.' + fraction if fraction else '')


def sentence(value):
    text = text_of(value).strip()
    return text if text.endswith(('.', '?', '!')) or not text else text + '.'


def spoken(d):
    how = text_of([d.get('language'), d.get('delivery')])
    return d['speaker'] + (f' ({how})' if how else '') + f': "{d["line"]}"'


def shot_prose(s):
    """Keep transitions, camera instructions, sound and dialogue on the shot they belong to."""
    beats = s.get('beats')
    parts = [s.get('transition_in'), [s.get('framing'), s.get('angle'), s.get('lens')], s.get('action'),
             ' then '.join(text_of(b) for b in beats) if isinstance(beats, list) else beats, s.get('camera_move')]
    lines = list(map(sentence, parts))
    if s.get('sfx'):
        lines.append('Sound: ' + sentence(s['sfx']))
    lines.extend(spoken(d) for d in s.get('dialogue') or [])
    return ' '.join(filter(None, lines))


def video_head(r):
    head = [sentence(r.get('summary')), sentence(r.get('style'))]
    for ref in r.get('references') or []:
        head.append(ref['label'].strip() + ': ' + sentence([ref['role'], ref.get('take')]))
    for subject in r.get('subjects') or []:
        if subject.get('anchors'):
            head.append(subject['id'] + ': ' + sentence(subject['anchors']))
    for k in ('setting', 'lighting'):
        if r.get(k):
            head.append(f'{k.capitalize()}: ' + sentence(r[k]))
    return ' '.join(filter(None, head))


def video_parts(r):
    lines = [shot_prose(s) for s in r['shots']]
    if r.get('end_frame'):
        lines[-1] += ' End frame: ' + sentence(r['end_frame'])
    audio = 'Audio: ' + sentence(r['audio']) if r.get('audio') else ''
    return video_head(r), lines, audio


def kling3_request(r):
    """POST /text-to-video/kling-3.0. Check the assembled strings, including cast, sound and end frame."""
    errors, warnings = [], []
    shots = r['shots']
    multi = len(shots) > 1
    if r.get('references') or (r.get('target') or {}).get('mode') not in (None, 'text', 't2v', 'text-to-video'):
        errors.append('kling3 is text-to-video only: use the matching attachment or editing endpoint')
    source = r.get('settings') or {}
    settings = {'duration': int(shots[-1]['end_s']), 'multi_shot': multi, 'audio': 'off'}
    choices = {'resolution': ('720p', '1080p', '4k'), 'aspect_ratio': ('16:9', '9:16', '1:1'),
               'audio': ('native', 'on', 'off')}
    for key, value in source.items():
        if key == 'duration_s':
            continue
        if key not in choices:
            errors.append(f'unsupported Kling 3.0 text-to-video setting: {key}')
        elif value not in choices[key]:
            errors.append(f'{key} must be one of {", ".join(choices[key])}')
        else:
            settings[key] = 'native' if value == 'on' else value
    if settings['audio'] == 'off' and (r.get('audio') or any(s.get('dialogue') or s.get('sfx') for s in shots)):
        warnings.append('Kling audio is off: set settings.audio to native for sound or add it in post')
    head, lines, audio = video_parts(r)
    lines[0] = (head + ' ' + lines[0]).strip()
    lines[-1] = (lines[-1] + ' ' + audio).strip()
    parts = []
    for i, (shot, words) in enumerate(zip(shots, lines), 1):
        if not words:
            errors.append(f'shot {i} needs a description')
        if multi:
            if ';' in words:
                errors.append(f'shot {i}: semicolons delimit shots, use timestamps or reword the line')
            if len(words) > 512:
                errors.append(f'shot {i} uses {len(words)} characters, shorten to 512')
            words = f"shot {i}, {int(shot['end_s'] - shot['start_s'])}, {words};"
        parts.append(words)
    prompt = ' '.join(parts)
    if len(prompt) > 3072:
        errors.append(f'Kling 3.0 prompt uses {len(prompt)} characters, limit 3072')
    elif len(prompt) > 2500:
        warnings.append('Kling recommends at most 2500 characters')
    return {'prompt': prompt, 'settings': settings}, errors, warnings


def compile_video(r, to):
    if to in ('kling', 'kling3'):
        errors, _ = check_video(r, to)
        if errors:
            raise RecordError(' '.join(errors))
    if to == 'kling3':
        body, errors, _ = kling3_request(r)
        if errors:
            raise RecordError(' '.join(errors))
        return json.dumps(body, ensure_ascii=False, indent=2)
    shots = r['shots']
    head, lines, audio = video_parts(r)
    if to == 'kling':
        settings = r.get('settings') or {}
        payload = {'multi_shot': len(shots) > 1, 'shot_type': 'customize' if len(shots) > 1 else None,
                   'multi_prompt': [{'index': i + 1, 'prompt': lines[i], 'duration': int(s['end_s'] - s['start_s'])} for i, s in enumerate(shots)] if len(shots) > 1 else None,
                   'prompt': ' '.join(filter(None, [head, audio, lines[0] if len(shots) == 1 else ''])),
                   'duration': int(settings['duration_s']) if settings.get('duration_s') else None,
                   'aspect_ratio': settings.get('aspect_ratio')}
        return json.dumps({k: v for k, v in payload.items() if v is not None}, ensure_ascii=False, indent=2)
    if to == 'sora':
        out = [head, '', 'Cinematography:']
        out += [f'- {s.get("framing", "shot")} {ts(s["start_s"])}-{ts(s["end_s"])}: ' +
                text_of([s.get('angle'), s.get('lens'), s.get('camera_move')]) for s in shots]
        out += ['', 'Actions:'] + ['- ' + text_of([s.get('transition_in'), s.get('action'), s.get('beats')]) for s in shots]
        if r.get('end_frame'):
            out.append('End frame: ' + sentence(r['end_frame']))
        dialogue = [spoken(d) for s in shots for d in s.get('dialogue') or []]
        if dialogue:
            out += ['', 'Dialogue:'] + ['- ' + line for line in dialogue]
        sounds = text_of([r.get('audio')] + [s.get('sfx') for s in shots])
        if sounds:
            out += ['', f'Background Sound: {sounds}']
        return '\n'.join(out)
    if to == 'timestamps':
        lines = [f'[{ts(s["start_s"])}-{ts(s["end_s"])}] {line}' for s, line in zip(shots, lines)]
        return '\n'.join(filter(None, [head, *lines, audio]))
    return ' '.join(filter(None, [head, ' Then '.join(lines), audio]))


EXAMPLES = {
    'image': {'kind': 'image', 'target': {'model': 'ideogram'},
              'summary': 'A poster for a summer jazz night: a saxophonist silhouetted against a low orange sun over a river',
              'subjects': [{'description': 'saxophonist in silhouette', 'position': 'lower left third', 'pose': 'playing, horn raised', 'bbox': [420, 80, 900, 420]}],
              'text': [{'text': 'JAZZ NAD WISŁĄ', 'font': 'bold condensed sans-serif', 'color': '#F6E7C1', 'location': 'top centre', 'bbox': [60, 120, 220, 880]},
                       {'text': '12.07 · 20:00', 'font': 'same family, regular', 'color': '#F6E7C1', 'location': 'below the title'}],
              'background': 'a wide river at dusk, the far bank as a dark line',
              'composition': 'vertical poster, large sky, text zone at the top kept clear',
              'lighting': {'conditions': 'low sun just above the horizon', 'direction': 'backlight', 'shadows': 'long, soft'},
              'color_palette': ['#E8742A', '#2B1B3D', '#F6E7C1'],
              'style': {'art_style': 'flat screen-print illustration with grain', 'medium': 'poster', 'mood': 'warm, unhurried'},
              'use_context': 'A3 event poster and a 4:5 social post', 'params': {'aspect_ratio': '2:3'}},
    'video': {'kind': 'video', 'target': {'model': 'kling3'}, 'settings': {'duration_s': 8, 'aspect_ratio': '9:16', 'audio': 'on'},
              'summary': 'A baker opens her small bakery at dawn and sets out the first tray of bread.',
              'subjects': [{'id': 'baker', 'anchors': 'a woman in her forties with short grey hair, flour-dusted navy apron'}],
              'style': 'warm documentary look, soft grain, palette of cream, navy and golden crust',
              'setting': 'a narrow bakery with wooden shelves, just before sunrise', 'lighting': 'low warm window light, cool blue street light outside',
              'shots': [{'index': 1, 'start_s': 0, 'end_s': 4, 'framing': 'medium shot', 'lens': '35 mm', 'camera_move': 'slow push in',
                         'action': 'she unlocks the door and flips the sign to open', 'sfx': ['key in the lock', 'door bell']},
                        {'index': 2, 'start_s': 4, 'end_s': 8, 'framing': 'close-up', 'lens': '50 mm', 'camera_move': 'static',
                         'action': 'she slides a tray of loaves onto the shelf and smiles', 'dialogue': [{'speaker': 'baker', 'line': 'First batch is ready.', 'delivery': 'quietly, pleased'}]}],
              'audio': 'room tone of an oven humming, distant street'}}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('check')
    c.add_argument('record')
    c.add_argument('--model')
    c.add_argument('--json', action='store_true')
    k = sub.add_parser('compile')
    k.add_argument('record')
    k.add_argument('--to', required=True, choices=['ideogram', 'flux2', 'prose', 'kling3', 'kling', 'sora', 'timestamps'])
    e = sub.add_parser('example')
    e.add_argument('kind', choices=['image', 'video'])
    args = ap.parse_args(argv)
    try:
        if args.cmd == 'example':
            print(json.dumps(EXAMPLES[args.kind], ensure_ascii=False, indent=2))
            return 0
        r = load(args.record)
        if args.cmd == 'check':
            errors, warnings = check(r, args.model)
            if args.json:
                print(json.dumps({'errors': errors, 'warnings': warnings}, ensure_ascii=False, indent=2))
            else:
                print('\n'.join([f'error: {x}' for x in errors] + [f'warning: {x}' for x in warnings]) or 'clean')
            return 1 if errors else 0
        image_targets, video_targets = ('ideogram', 'flux2', 'prose'), ('kling3', 'kling', 'sora', 'timestamps', 'prose')
        if args.to not in (image_targets if r['kind'] == 'image' else video_targets):
            raise RecordError(f'--to {args.to} does not apply to a {r["kind"]} record')
        errors, warnings = check(r, args.to)
        if errors:
            print('\n'.join(f'error: {x}' for x in errors), file=sys.stderr)
            return 1
        for w in warnings:
            print(f'warning: {w}', file=sys.stderr)
        if r['kind'] == 'image':
            print({'ideogram': compile_ideogram, 'flux2': compile_flux2, 'prose': compile_image_prose}[args.to](r))
        else:
            print(compile_video(r, args.to))
        return 0
    except RecordError as err:
        print(f'prompt_record: {err}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
