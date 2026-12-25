#!/usr/bin/env python3
"""Check a companion's framecore-task-result/1 before Studio uses it: shared schema, companion registry, output bytes.

With --request, the result must also answer that request (task id, operation or its plan, command, input hashes).
Re-hashes requested local inputs on success and every declared output and records each one as not_reviewed; it never opens media or judges quality.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[2] / 'pipeline-core' / 'assets'
SCHEMA = ASSETS / 'companion-contract.schema.json'
REGISTRY = ASSETS / 'companion-registry.json'
TYPES = {'object': dict, 'array': list, 'string': str, 'boolean': bool, 'null': type(None)}


def _is(value, name):
    if name == 'integer':
        return isinstance(value, int) and not isinstance(value, bool)
    if name == 'number':
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    return isinstance(value, TYPES[name])


def schema_errors(value, rule, root, path='result'):
    """The JSON Schema keywords the shared contract uses; an empty list means the value conforms."""
    errors = []
    if '$ref' in rule:
        rule = root['$defs'][rule['$ref'].rsplit('/', 1)[-1]]
    if 'anyOf' in rule:
        if all(schema_errors(value, r, root, path) for r in rule['anyOf']):
            errors.append(f'{path}: matches no allowed shape')
        return errors
    if 'const' in rule and value != rule['const']:
        errors.append(f'{path}: expected {rule["const"]!r}')
    if 'enum' in rule and value not in rule['enum']:
        errors.append(f'{path}: {value!r} not in {rule["enum"]}')
    if 'type' in rule:
        names = rule['type'] if isinstance(rule['type'], list) else [rule['type']]
        if not any(_is(value, n) for n in names):
            return errors + [f'{path}: expected {"/".join(names)}']
    if isinstance(value, str):
        if len(value) < rule.get('minLength', 0):
            errors.append(f'{path}: too short')
        if 'pattern' in rule and not re.fullmatch(rule['pattern'].lstrip('^').rstrip('$'), value):
            errors.append(f'{path}: does not match {rule["pattern"]}')
    if _is(value, 'number') and 'minimum' in rule and value < rule['minimum']:
        errors.append(f'{path}: below {rule["minimum"]}')
    if isinstance(value, dict):
        errors += [f'{path}: missing {k}' for k in rule.get('required', []) if k not in value]
        for key, sub in rule.get('properties', {}).items():
            if key in value:
                errors += schema_errors(value[key], sub, root, f'{path}.{key}')
    if isinstance(value, list) and 'items' in rule:
        for i, item in enumerate(value):
            errors += schema_errors(item, rule['items'], root, f'{path}[{i}]')
    return errors


def sha256(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def request_mismatches(doc, request, base):
    """Why this result does not answer the request Studio sent: task, provider operation and command, inputs."""
    problems = []
    if doc.get('task_id') != request.get('task_id'):
        problems.append(('TASK_MISMATCH', f'result task {doc.get("task_id")!r}, request task {request.get("task_id")!r}'))
    got, asked = doc.get('provider') or {}, request.get('provider') or {}
    for key in ('plugin', 'capability'):
        if got.get(key) != asked.get(key):
            problems.append(('OPERATION_MISMATCH', f'result {key} {got.get(key)!r}, request {asked.get(key)!r}'))
    if got.get('operation') not in (asked.get('operation'), f'plan_{asked.get("operation")}'):
        problems.append(('OPERATION_MISMATCH', f'result operation {got.get("operation")!r}, request {asked.get("operation")!r}'))
    if asked.get('command') is not None and got.get('command') != asked['command']:
        problems.append(('OPERATION_MISMATCH', f'result command {got.get("command")!r}, request {asked["command"]!r}'))

    def pairs(files):
        return {((base / item['path']).resolve(), item['sha256']) for item in files}

    try:
        wanted = pairs(request.get('inputs', []))
        given = pairs(doc['inputs'])
        for path, digest in wanted:
            if (path, digest) not in given:
                problems.append(('INPUT_MISMATCH', f'input missing or with other bytes in result: {path}'))
            elif doc['status'] in ('succeeded', 'partial') and (not path.is_file() or sha256(path) != digest):
                problems.append(('INPUT_MISMATCH', f'input missing or changed on disk: {path}'))
    except (OSError, ValueError, RuntimeError) as exc:
        problems.append(('INPUT_MISMATCH', f'cannot verify requested inputs: {exc}'))
    return problems


def production_pair(doc, outputs, base):
    """Open Assets v1 returns one file and its checked source record. Other receipts stay inspectable."""
    if doc['provider']['operation'] not in ('verify', 'download') or doc['status'] != 'succeeded':
        return False
    asset = doc.get('asset') or {}
    licence = asset.get('licence')
    if len(outputs) != 2 or not isinstance(licence, dict) or licence.get('technical_test_only') is not False:
        return False
    by_role = {item.get('role'): item for item in outputs}
    media, record = by_role.get('media'), by_role.get('sidecar')
    if not media or not record or not media.get('sidecar'):
        return False
    if record.get('derived_from') != [media['sha256']] or record['bytes'] > 1024 * 1024:
        return False
    # Read only the already verified sibling, never an arbitrary sidecar pointer.
    try:
        path = Path(record['path'])
        if str(path) != media['path'] + '.asset.json' or (base / media['sidecar']).resolve() != path:
            return False
        row = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError, RuntimeError):
        return False
    if not isinstance(row, dict) or row.get('technical_test_only') is not False:
        return False
    # The same item can have multiple renditions. Do not use a credit or rendition
    # from a different receipt, even if the media and sidecar hashes both match.
    credits = asset.get('credits', {})
    if not isinstance(credits, dict) or credits.get('creator') != row.get('creator'):
        return False
    for key, field in (('source_url', 'source_page'), ('attribution', 'attribution'),
                       ('selected_variant', 'selected_variant')):
        if asset.get(key) != row.get(field):
            return False
    rights = licence.get('rights_status')
    if rights != 'eligible' and not (rights == 'review_sa' and licence.get('share_alike_accepted') is True
                                     and row.get('share_alike_accepted') is True):
        return False
    expected = {'sha256': media['sha256'], 'bytes': media['bytes'], 'saved_path': media['path'],
                'provider': asset.get('provider'), 'id': asset.get('asset_id'), 'rights_status': rights,
                'license': licence.get('name'), 'license_url': licence.get('url')}
    return row.get('task_id') == doc['task_id'] and all(
        value and row.get(key) == value for key, value in expected.items())


def check(doc, base, request=None):
    """request: the framecore-task-request/1 Studio sent; with it, a result for another task, operation, command
    or input bytes fails. Omitting it skips request binding."""
    errors = []
    def fail(code, detail):
        errors.append({'code': code, 'detail': detail})
    root = json.loads(SCHEMA.read_text(encoding='utf-8'))
    for problem in schema_errors(doc, root['$defs']['result'], root):
        fail('SCHEMA', problem)
    if request is not None:
        for problem in schema_errors(request, root['$defs']['request'], root, 'request'):
            fail('REQUEST_SCHEMA', problem)
        if not errors and request['origin'] == 'studio' and not (request['task_id'] or '').strip():
            fail('REQUEST_SCHEMA', 'Studio requests need a nonempty task_id')
    if errors:
        return {'status': 'FAIL', 'errors': errors, 'ledger_entry': None}
    provider = doc['provider']
    companion = json.loads(REGISTRY.read_text(encoding='utf-8'))['companions'].get(provider['plugin'])
    capability = (companion or {}).get('capabilities', {}).get(provider.get('capability'))
    if not capability:
        fail('UNKNOWN_PROVIDER', f'{provider["plugin"]}/{provider.get("capability")} is not a registered companion capability')
    else:
        operations = capability.get('envelope_operations', capability['operations'] + capability.get('separate_tools', []))
        if provider['operation'] not in operations:
            fail('UNKNOWN_PROVIDER', f'{provider["operation"]!r} is not a {provider["plugin"]}/{provider["capability"]} task operation')
    for code, detail in request_mismatches(doc, request, base) if request is not None else ():
        fail(code, detail)
    # FrameCut 0.26.2 copied the requested operation onto its render-only receipt.
    commands = doc['commands_run']
    if (provider['plugin'] == 'framecut' and provider['operation'] != 'render'
            and doc['status'] in ('succeeded', 'partial') and len(commands) == 1
            and commands[0]['argv'][:3] == ['framecut.py', 'verify', '--bundle']):
        fail('OPERATION_MISMATCH', 'A FrameCut render bundle only verifies a render')
    # Whoever builds does not grade: a success over the result's own failed check is refused (K-1).
    failed = [e.get('check') for e in doc.get('verification_evidence') or [] if e.get('result') == 'fail']
    if failed and doc['status'] in ('succeeded', 'partial'):
        fail('STATUS_CONTRADICTS_EVIDENCE', f"status {doc['status']!r} with failed checks: {', '.join(map(str, failed))}")
    notes = []
    reviewed = (companion or {}).get('reviewed', {}).get('version')
    if capability and reviewed and provider.get('version') != reviewed:
        notes.append(f'{provider["plugin"]} {provider.get("version")} ran; Studio reviewed {reviewed}')
    outputs = []
    for item in doc['outputs']:
        path = base / item['path']
        try:
            path = path.resolve()
            if not path.is_file():
                fail('OUTPUT_MISSING', str(path))
                continue
            actual, size = sha256(path), path.stat().st_size
        except (OSError, ValueError, RuntimeError) as exc:
            fail('OUTPUT_UNREADABLE', f'{path}: {exc}')
            continue
        if actual != item['sha256']:
            fail('HASH_MISMATCH', f'{path}: declared {item["sha256"]}, actual {actual}')
            continue
        if item.get('bytes') is not None and item['bytes'] != size:
            fail('SIZE_MISMATCH', f'{path}: declared {item["bytes"]} bytes, actual {size}')
            continue
        outputs.append({'path': str(path), 'sha256': actual, 'bytes': size,
                        'media_kind': item.get('media_kind'), 'review': 'not_reviewed',
                        **{key: item[key] for key in ('role', 'sidecar', 'derived_from') if key in item}})
    placeable = doc['status'] in ('succeeded', 'partial') and bool(outputs) and not errors
    if placeable and provider['capability'] == 'open-assets' and not production_pair(doc, outputs, base):
        placeable = False
        notes.append('Inspection only. Production needs an eligible file and its matching Open Assets source record.')
    if placeable and provider['capability'] == 'framemotion' and provider['operation'] == 'render':
        if not any(item['result'] == 'pass' for item in doc['verification_evidence']):
            placeable = False
            notes.append('Inspection only. No passing motion render checks were reported.')
    entry = {'task_id': doc['task_id'], 'provider': provider, 'status': doc['status'],
             'placeable': placeable,
             'readiness': doc['readiness']['state'], 'outputs': outputs, 'warnings': doc['warnings'],
             'errors': doc['errors'], 'unexecuted_checks': doc['unexecuted_checks'], 'intake_warnings': notes}
    return {'status': 'FAIL' if errors else 'PASS',
            'scope': ('Contract shape, registered provider, ' + ('the request it answers, ' if request else 'no request binding, ')
                      + 'and file checks only. No media inspection, rights clearance or quality review.'),
            'errors': errors, 'ledger_entry': None if errors else entry}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='cmd', required=True)
    one = sub.add_parser('check', help='check one result file')
    one.add_argument('result')
    one.add_argument('--base', help='folder the companion ran in; relative input and output paths resolve against it '
                     '(default: the folder holding the result file)')
    one.add_argument('--request', help='the framecore-task-request/1 Studio sent; the result must answer it')
    one.add_argument('--json', action='store_true')
    args = parser.parse_args(argv)
    path = Path(args.result)
    try:
        doc = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        print(f'companion_intake: cannot read {path}: {exc}', file=sys.stderr)
        return 2
    request = None
    if args.request is not None:
        try:
            request = json.loads(Path(args.request).read_text(encoding='utf-8'))
        except (OSError, ValueError) as exc:
            print(f'companion_intake: cannot read {args.request}: {exc}', file=sys.stderr)
            return 2
        if request is None:  # Explicit JSON null must not disable binding.
            request = {}
    report = check(doc, Path(args.base).resolve() if args.base else path.resolve().parent, request)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(report['status'])
        for error in report['errors']:
            print(f'  {error["code"]}: {error["detail"]}')
    return 0 if report['status'] == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main())
