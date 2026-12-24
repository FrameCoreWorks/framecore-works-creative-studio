#!/usr/bin/env python3
"""brand-kit launcher: website evidence, a draft Studio brand kit, the brand's DNA, and a local catalog of revisions."""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import catalog  # noqa: E402
import dna  # noqa: E402
import draft as drafting  # noqa: E402
import site_fetch  # noqa: E402
import style  # noqa: E402


def _write(path, data):
    text = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    if path in (None, '-'):
        sys.stdout.write(text)
    else:
        pathlib.Path(path).write_text(text, encoding='utf-8')


def _read(path):
    return json.loads(pathlib.Path(path).read_text(encoding='utf-8'))


def cmd_extract(args):
    if args.html and args.url:
        raise ValueError('give either a URL or --html, not both')
    if args.html:
        base = args.base_url or pathlib.Path(args.html).resolve().as_uri()
        collected = {'start_url': base,
                     'pages': [{'url': base, 'status': 'local-file',
                                'html': pathlib.Path(args.html).read_text(encoding='utf-8', errors='replace')}],
                     'stylesheets': [{'url': str(c), 'status': 'local-file',
                                      'css': pathlib.Path(c).read_text(encoding='utf-8', errors='replace')}
                                     for c in args.css]}
    elif args.url:
        collected = site_fetch.collect(args.url, pages=args.pages)
    else:
        raise ValueError('give a URL or --html FILE')
    evidence = style.build_evidence(collected)
    _write(args.out, evidence)
    fetched = sum(1 for p in evidence['pages'] if p['status'] in (200, 'local-file'))
    print(f"pages read: {fetched}/{len(evidence['pages'])}, stylesheets: {len(evidence['stylesheets'])}, "
          f"colours: {len(evidence['colours'])}, fonts: {len(evidence['fonts'])}, logos: {len(evidence['logos'])}",
          file=sys.stderr)


def cmd_draft(args):
    kit, ledger = drafting.draft(_read(args.evidence))
    _write(args.out, kit)
    if args.ledger:
        _write(args.ledger, {'method': 'static-html-css', 'evidence': args.evidence, 'rows': ledger})
    unknown = sum(1 for row in ledger if row['status'] == 'unknown')
    print(f'draft written; {unknown} fields Unknown, see the ledger', file=sys.stderr)


def cmd_save(args):
    kit = _read(args.kit)
    saved = catalog.name_mismatch(kit, args.brand, args.root)
    if saved:
        print(f"warning: {catalog.slugify(args.brand)} holds kits for {saved!r}, this kit is {kit.get('name')!r}; "
              'use another --brand for a different company', file=sys.stderr)
    rev = catalog.save(kit, args.brand, args.root, note=args.note)
    print(f'saved {catalog.slugify(args.brand)} revision {rev}')


def cmd_list(args):
    brands = catalog.list_brands(args.root)
    if args.json:
        _write(None, brands)
    else:
        for b in brands:
            print(f"{b['brand']}  rev {b['latest']}  {b['saved']}  {b['note']}")


def cmd_show(args):
    _write(None, catalog.show(args.brand, args.root, args.rev))


def cmd_diff(args):
    lines = catalog.diff(catalog.show(args.brand, args.root, args.a), catalog.show(args.brand, args.root, args.b))
    print('\n'.join(lines) if lines else 'no changes')


def cmd_check(args):
    errors, gaps, unconfirmed = dna.check(_read(args.kit), pathlib.Path(args.kit).resolve().parent)
    for title, lines in (('ERROR', errors), ('missing', gaps), ('not confirmed by the user', unconfirmed)):
        for line in lines:
            print(f'{title}: {line}')
    if not errors and not gaps and not unconfirmed:
        print('PASS')
    return 1 if errors else 0


def cmd_card(args):
    text = dna.card(_read(args.kit), args.language)
    if args.out:
        with open(args.out, 'x', encoding='utf-8') as handle:
            handle.write(text)
    else:
        sys.stdout.write(text)


def cmd_passport(args):
    path, filled, kept, skipped = dna.to_passport(_read(args.kit), args.kit, args.passport, args.title, args.language)
    print(f'{path}: ' + (f'filled {", ".join(filled)}' if filled else 'nothing to fill'))
    if kept:
        print('kept as the project has it, different from the brand: ' + ', '.join(kept))
    if skipped:
        print('left out, the user has not confirmed: ' + ', '.join(skipped))


def cmd_learn(args):
    kit = dna.learn(_read(args.kit), args.used, args.where, args.decision, args.reason)
    if args.brand and catalog.name_mismatch(kit, args.brand, args.root):
        raise ValueError(f'{args.brand!r} in the catalog is another company than {kit.get("name")!r}; nothing was written')
    if args.brand:
        catalog.validate(kit)
    _write(args.kit, kit)
    print(f'{args.kit} updated')
    if args.brand:
        print(f'saved {catalog.slugify(args.brand)} revision {catalog.save(kit, args.brand, args.root, note=args.used or args.decision)}')


def cmd_pack(args):
    names, left_out = dna.pack(_read(args.kit), args.kit, args.out, args.language, not args.without_notes)
    print(f'{args.out}: ' + ', '.join(names))
    for line in left_out:
        print(f'left out: {line}')


def main(argv=None):
    parser = argparse.ArgumentParser(prog='brandkit.py', description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('extract', help='collect brand evidence from a public website or a saved page')
    p.add_argument('url', nargs='?')
    p.add_argument('--pages', type=int, default=3, help='pages to read, navigation first (max 8)')
    p.add_argument('--html', help='a saved HTML page instead of a URL')
    p.add_argument('--css', action='append', default=[], help='stylesheet files for --html')
    p.add_argument('--base-url', help='the page address for --html, to resolve links')
    p.add_argument('--out', default='evidence.json')
    p.set_defaults(func=cmd_extract)
    p = sub.add_parser('draft', help='draft brand-kit.json and its source ledger from evidence')
    p.add_argument('evidence')
    p.add_argument('--out', default='brand-kit.draft.json')
    p.add_argument('--ledger', default='brand-kit.sources.json')
    p.set_defaults(func=cmd_draft)
    for name, func in (('save', cmd_save), ('list', cmd_list), ('show', cmd_show), ('diff', cmd_diff)):
        p = sub.add_parser(name)
        p.add_argument('--root', help='catalog folder (default BRAND_KIT_ROOT or ~/.framecore-studio/brand-kits)')
        p.set_defaults(func=func)
        if name == 'save':
            p.add_argument('kit')
            p.add_argument('--brand', required=True)
            p.add_argument('--note', default='')
        elif name == 'list':
            p.add_argument('--json', action='store_true')
        else:
            p.add_argument('brand')
            if name == 'show':
                p.add_argument('--rev', type=int)
            else:
                p.add_argument('a', type=int)
                p.add_argument('b', type=int)
    for name, func, text in (('check', cmd_check, 'what the brand DNA lacks and what the user has not confirmed'),
                             ('card', cmd_card, 'the brand on one page, for a person or another tool'),
                             ('passport', cmd_passport, 'start a project passport from the brand, or fill its empty fields'),
                             ('learn', cmd_learn, 'remember an idea that was made or a decision of the client'),
                             ('pack', cmd_pack, 'one ZIP with the kit, card, DESIGN.md, logo and shareable fonts')):
        p = sub.add_parser(name, help=text)
        p.add_argument('kit')
        p.set_defaults(func=func)
        if name in ('card', 'pack'):
            p.add_argument('--language', choices=sorted(dna.LABELS), default='en')
        if name == 'card':
            p.add_argument('--out')
        elif name == 'pack':
            p.add_argument('--out', required=True)
            p.add_argument('--without-notes', action='store_true', help='leave out ideas already made and decisions')
        elif name == 'passport':
            p.add_argument('--title', default='')
            p.add_argument('--language', default='', help="the audience's language")
            p.add_argument('--passport', default='framecore-passport.json')
        elif name == 'learn':
            p.add_argument('--used', default='')
            p.add_argument('--where', default='')
            p.add_argument('--decision', default='')
            p.add_argument('--reason', default='')
            p.add_argument('--brand', help='also save a new revision in the catalog')
            p.add_argument('--root')
    args = parser.parse_args(argv)
    try:
        return args.func(args) or 0
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f'brandkit: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
