#!/usr/bin/env python3
"""Draw random idea seeds, one set per direction. Standard library only; reads seeds.json, writes and sends nothing."""
import argparse
import json
import random
from pathlib import Path

KINDS = ('viewpoint', 'world', 'turn')


def draw(seeds, count, rng):
    """Return `count` sets; no seed repeats within one draw."""
    picks = {kind: rng.sample(seeds[kind], count) for kind in (*KINDS, 'limit')}
    return [{kind: picks[kind][i] for kind in picks} for i in range(count)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directions', type=int, default=3, help='how many sets to draw, 1 to 8 (default 3)')
    parser.add_argument('--seed', type=int, help='repeat an earlier draw')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    if not 1 <= args.directions <= 8:
        parser.error('--directions must be from 1 to 8')
    seed = random.SystemRandom().randrange(1_000_000) if args.seed is None else args.seed
    seeds = json.loads((Path(__file__).parent / 'seeds.json').read_text(encoding='utf-8'))
    sets = draw(seeds, args.directions, random.Random(seed))
    if args.json:
        print(json.dumps({'seed': seed, 'sets': sets}, ensure_ascii=False, indent=1))
        return
    for number, item in enumerate(sets, 1):
        print(f'{number}. ' + ' | '.join(f'{kind}: {text}' for kind, text in item.items()))
    print(f'(repeat with --seed {seed})')


if __name__ == '__main__':
    main()
