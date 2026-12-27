#!/usr/bin/env python3
"""Export a video prompt pack, one generator request per row, and check it before any credits are spent.

  python3 prompt_pack.py pack.json --out-dir prompts/              # pack-prompts.md, .csv and .jsonl
  python3 prompt_pack.py pack.json --plan shot-plan.json --out-dir prompts/

Reference paths are relative to pack.json. URLs with missing targets are flagged. No URL is opened.
Example pack.json
  {"project": "Miód z Beskidów", "model": "the generator the user named", "aspect": "9:16",
   "shots": [{"id": "S01", "prompt": "...", "negative": "...", "duration_s": 4, "references": ["refs/jar.png"],
              "seed": 12, "notes": "..."}]}

Each row usually takes the planned shot ID. With --plan a single multi-shot job can instead specify
"id": "J1", "covers": ["S01", "S02"] for consecutive cuts. Check internal timings in the request separately.
Markdown and JSONL retain the mapping. CSV keeps the original bulk columns.

Findings: a repeated or missing job ID, an empty prompt, a duration that is not positive, a reference file that does not
exist, and with --plan missing or short durations, unmatched jobs or shots and unbound reference aliases.
In a Studio shot plan compare required_refs with bound_refs per shot. A path in the pack cannot prove which
alias it supplies. Check the actual attachments separately. Plan IDs and intervals must be unambiguous. The Markdown
holds each prompt in its own block exactly as written; the CSV and JSONL suit bulk tools. Nothing is sent to a
generator. Exit codes: 0 written without findings, 1 written with findings, 2 bad input or an output that exists.
"""
import re
import argparse
import csv
import io
import json
import math
import sys
from pathlib import Path
from urllib.parse import urlsplit


class InputError(Exception):
    pass


def copy_block(text):
    longest = max((len(run) for run in re.findall(r'`+', text)), default=0)
    fence = '`' * max(3, longest + 1)
    return [fence + 'text', text, fence, '']


def has_url_target(ref):
    try:
        parts = urlsplit(ref)
        if parts.scheme in ('http', 'https'):
            return bool(parts.hostname) and not re.search(r'\s', parts.netloc)
        return bool(parts.scheme and (parts.netloc.strip() or parts.path.strip('/ ')))
    except ValueError:
        return False


def finite(n):
    return type(n) is int or (type(n) is float and math.isfinite(n))


def known_id(value):
    return (isinstance(value, str) and value == value.strip()
            and value.lower() not in ('', 'unknown', 'unverified'))


def plan_intervals(path, findings):
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    shots = data.get('shots') if isinstance(data, dict) else None
    if not isinstance(shots, list) or not shots:
        raise InputError('the plan needs a nonempty list of shots')
    intervals = {}
    for i, shot in enumerate(shots, 1):
        sid = shot.get('id') if isinstance(shot, dict) else None
        if not known_id(sid) or sid in intervals:
            raise InputError(f'plan shot {i}: use a known, unique shot ID without surrounding spaces')
        start, end = shot.get('start_s'), shot.get('end_s')
        if not finite(start) or not finite(end) or start < 0 or end <= start:
            raise InputError(f'{sid}: invalid plan interval, check start_s and end_s')
        for key in ('required_refs', 'bound_refs'):
            refs = shot.get(key, [])
            if not isinstance(refs, list) or any(
                    not isinstance(r, str) or r.strip().lower() in ('', 'unknown', 'unverified') for r in refs):
                raise InputError(f'{sid}: plan {key} must list known reference aliases')
        required = shot.get('required_refs', [])
        if len(set(required)) != len(required):
            raise InputError(f'{sid}: required_refs repeats an alias')
        if shot.get('continuity_requirement') == 'strict' and not required:
            findings.append(f'{sid}: strict continuity needs a reference in required_refs')
        missing = [r for r in required if r not in shot.get('bound_refs', [])]
        if missing:
            findings.append(f'{sid}: unbound plan references: {", ".join(missing)}')
        intervals[sid] = (start, end)
    return intervals


def coverage(row, sid, plan):
    if 'covers' not in row:
        return [sid] if sid in plan else []
    ids = row['covers']
    if not plan or not isinstance(ids, list) or not ids or any(not known_id(s) or s not in plan for s in ids):
        raise InputError(f'{sid}: covers needs shot IDs from --plan')
    order = list(plan)
    first = order.index(ids[0])
    if order[first:first + len(ids)] != ids or any(
            abs(plan[a][1] - plan[b][0]) > 1e-9 for a, b in zip(ids, ids[1:])):
        raise InputError(f'{sid}: covers needs consecutive shots in plan order with no gaps or overlaps')
    return ids


def main(argv=None):
    parser = argparse.ArgumentParser(description='Export and check a video prompt pack.')
    parser.add_argument('pack')
    parser.add_argument('--plan', help='shot plan JSON with shots {id, start_s, end_s}')
    parser.add_argument('--out-dir', required=True)
    args = parser.parse_args(argv)
    try:
        source = Path(args.pack)
        pack = json.loads(source.read_text(encoding='utf-8'))
        shots = pack.get('shots') if isinstance(pack, dict) else None
        if not isinstance(shots, list) or not shots:
            raise InputError('the pack needs a list of shots')
        findings, seen, covered = [], set(), set()
        plan = plan_intervals(args.plan, findings) if args.plan else {}
        for i, shot in enumerate(shots, 1):
            if not isinstance(shot, dict):
                raise InputError(f'shot {i} must be an object')
            sid = shot.get('id')
            if not known_id(sid):
                findings.append(f'shot {i}: use a known text ID without surrounding spaces')
                sid = ''
            elif sid in seen:
                findings.append(f'shot {i}: ID missing or repeated ({sid})')
            seen.add(sid)
            for key in ('prompt', 'negative'):
                if shot.get(key) is not None and not isinstance(shot[key], str):
                    raise InputError(f'{sid or i}: {key} must be the pasteable text, separate from the request settings')
            if not (shot.get('prompt') or '').strip():
                findings.append(f'{sid or i}: empty prompt')
            duration = shot.get('duration_s')
            if duration is not None and not (finite(duration) and duration > 0):
                findings.append(f'{sid or i}: duration_s must be a positive number of seconds')
            refs = shot.get('references')
            if refs is not None and (not isinstance(refs, list) or not all(isinstance(r, str) for r in refs)):
                raise InputError(f'{sid or i}: references must be a list of paths or URLs')
            for position, ref in enumerate(refs or [], 1):
                if '://' in ref:
                    if not has_url_target(ref):
                        findings.append(f'{sid or i}: incomplete reference URL at position {position}')
                elif not (source.parent / ref).is_file():
                    findings.append(f'{sid or i}: reference not found: {ref}')
            ids = coverage(shot, sid, plan)
            for planned in ids:
                if planned in covered:
                    findings.append(f'{planned}: planned shot covered by multiple jobs')
                covered.add(planned)
            if ids:
                need = plan[ids[-1]][1] - plan[ids[0]][0]
                unit = 'shot' if len(ids) == 1 else 'sequence'
                if duration is None:
                    findings.append(f'{sid}: missing duration_s for a {need:.12g} s {unit}')
                elif finite(duration) and duration > 0 and duration + 1e-9 < need:
                    findings.append(f'{sid}: {duration} s of video for a {need:.12g} s {unit}')
            elif sid and plan:
                findings.append(f'{sid}: prompt without a planned shot')
        for sid in plan:
            if sid not in covered:
                findings.append(f'{sid}: planned shot without a prompt')
        stem = re.sub(r'(\.(example|motion-score|motion|shot-plan|shots|edit|board|prompts|plan|static))*\.json$', '', source.name)
        folder = Path(args.out_dir)
        files = {folder / f'{stem}-prompts.md': None, folder / f'{stem}-prompts.csv': None, folder / f'{stem}-prompts.jsonl': None}
        existing = [str(p) for p in files if p.exists()]
        if existing:
            raise InputError(f'output exists: {", ".join(existing)}')
        aspect = pack.get('aspect', '')
        md = [f"# {pack.get('project', stem)}: prompts", '', f"Generator: {pack.get('model', 'not named')}. Aspect: {aspect or 'per job'}. Jobs: {len(shots)}.", '']
        for shot in shots:
            meta = [f"{shot['duration_s']} s" if shot.get('duration_s') else '', shot.get('aspect', aspect), f"seed {shot['seed']}" if shot.get('seed') is not None else '']
            md += [f"## {shot.get('id', '')}", '', ' · '.join(str(m) for m in meta if m), '']
            if shot.get('covers'):
                md += ['Covers: ' + ', '.join(shot['covers']), '']
            md += copy_block(shot.get('prompt') or '')
            if shot.get('negative'):
                md += ['Negative:', ''] + copy_block(shot['negative'])
            if shot.get('references'):
                md += ['References: ' + ', '.join(str(r) for r in shot['references']), '']
            if shot.get('notes'):
                md += [f"Notes: {shot['notes']}", '']
        if findings:
            md += ['## Findings', ''] + [f'- {f}' for f in findings] + ['']
        table = io.StringIO()
        writer = csv.writer(table)
        writer.writerow(['id', 'duration_s', 'aspect', 'prompt', 'negative', 'references', 'seed'])
        for shot in shots:
            writer.writerow([shot.get('id', ''), shot.get('duration_s', ''), shot.get('aspect', aspect), shot.get('prompt', ''), shot.get('negative', ''),
                             ' | '.join(str(r) for r in shot.get('references') or []), shot.get('seed', '')])
        lines = ''.join(json.dumps({**shot, 'aspect': shot.get('aspect', aspect)}, ensure_ascii=False) + '\n' for shot in shots)
        folder.mkdir(parents=True, exist_ok=True)
        texts = ['\n'.join(md), '﻿' + table.getvalue(), lines]
        for path, text in zip(files, texts):
            path.write_text(text, encoding='utf-8', newline='')
    except (OSError, ValueError, InputError) as error:
        sys.stderr.write(f'{error}\n')
        return 2
    print(json.dumps({'files': [str(p) for p in files], 'shots': len(shots), 'findings': findings}, ensure_ascii=False))
    return 1 if findings else 0


if __name__ == '__main__':
    sys.exit(main())
