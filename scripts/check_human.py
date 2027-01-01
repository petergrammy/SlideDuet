"""Recompute blind preferences and perceived AI scores from public aggregates.

To rebuild the aggregates privately, match each offline ballot to its assignment
and use tally.py to score pairs. Sum pair preferences within each condition.
For online responses, match both slide codes to the same pair, undo left/right
swaps, and accumulate scores by tool and by matched demonstration condition.
Compare each online choice with that respondent's scores. Separately compare
offline choices with the two online mean scores for the corresponding pair.
Never publish response rows, item codes or the private pair table.
"""
from collections import Counter
from pathlib import Path

import study

DATA = Path(__file__).resolve().parents[1] / 'results' / 'human'
DEMO = {('A', 'T3'), ('A', 'T4'), ('A', 'T5'), ('B', 'T4')}


def table(name, keys, fields):
    """Read one row per group. Allow only the published aggregate columns."""
    groups = {}
    for row in study.read(DATA / (name + '.csv')):
        if list(row) != keys.split() + fields.split():
            raise ValueError(f'Unexpected columns in {name}')
        key = tuple(row[k] for k in keys.split())
        counts = {k: float(row[k]) if k == 'preference_sum' else int(row[k])
                  for k in fields.split()}
        if key in groups or min(counts.values()) < 0:
            raise ValueError(f'Duplicate group or negative value in {name}')
        groups[key] = Counter(counts)
    return groups


def preferences(group):
    """Average the three task shares equally, even if one vote is unknown."""
    win, tie, loss = (group[k] for k in ('win', 'tie', 'loss'))
    pairs, unknown = group['pairs'], group['unknown']
    if pairs != len(study.TASKS) or win + tie + loss + unknown != 2 * pairs:
        raise ValueError('Expected two offline votes per task')
    # In quarter units a win adds 2, a tie 1. With one valid vote in a
    # pair its contribution doubles. Only one U occurs in this release.
    extra = 4 * group['preference_sum'] - (2 * win + tie)
    possible = {0}
    if unknown:
        possible = {n for n, count in enumerate((loss, tie, win)) if count}
    if unknown > 1 or extra not in possible:
        raise ValueError('Inconsistent sum of pair preferences')
    return group['preference_sum'] / pairs


def check():
    offline = table('offline', 'demo_set tool strategy',
                    'pairs win tie loss unknown preference_sum')
    scores = table('online', 'tool', 'ratings score_sum')
    paired = table('online_paired', 'demo_set tool', 'comparisons p0_sum demo_sum')
    choices = table('agreement', 'source task', 'total tie unknown equal_score lower higher')
    coverage = table('coverage', '', 'offline_forms online_forms single_rated_pairs '
                     'double_rated_pairs opposite_directions')[()]

    expected = {('P0', t, 'P0') for t in study.OWNERS if t != 'T4'}
    expected.update((d, t, p) for d, t in DEMO for p in study.NEW)
    tools = {(t,) for t in study.OWNERS}
    if set(offline) != expected or set(paired) != DEMO or set(scores) != tools:
        raise ValueError('Unexpected tool or condition coverage')
    for group in offline.values():
        preferences(group)
    if sum(g['unknown'] for g in offline.values()) != 1:
        raise ValueError('Expected one unknown offline vote')

    single, double = coverage['single_rated_pairs'], coverage['double_rated_pairs']
    if coverage['opposite_directions'] > double or single + double > 51:
        raise ValueError('Invalid coverage of online comparisons')
    comparisons = single + 2 * double
    if sum(g['ratings'] for g in scores.values()) != 2 * comparisons:
        raise ValueError('Expected two online ratings per comparison')
    for g in scores.values():
        if g['ratings'] < 2 or g['score_sum'] > 100 * g['ratings']:
            raise ValueError('Invalid online ratings')
    for g in paired.values():
        if g['comparisons'] < 2 or max(g['p0_sum'], g['demo_sum']) > 100 * g['comparisons']:
            raise ValueError('Invalid matched scores')
    if sum(g['comparisons'] for g in paired.values()) > comparisons:
        raise ValueError('Too many matched scores')

    if set(choices) != {('online', t) for t in study.TASKS} | {('offline', 'all')}:
        raise ValueError('Unexpected comparison groups')
    for g in choices.values():
        if g['total'] != g['tie'] + g['unknown'] + g['equal_score'] + g['lower'] + g['higher']:
            raise ValueError('Comparison categories must be mutually exclusive')
    # Online: set aside preference ties before score ties. Offline: exclude
    # equal pair means first, then set aside tied or unknown preferences.
    total = Counter()
    for task in study.TASKS:
        total.update(choices['online', task])
    choices['online', 'all'] = total
    if choices['online', 'all']['total'] != comparisons:
        raise ValueError('Online comparison count disagrees with coverage')
    cross = choices['offline', 'all']
    if any(g['lower'] + g['higher'] == 0 for g in choices.values()):
        raise ValueError('No comparable choices')
    if cross['total'] != 2 * (single + double) or cross['equal_score'] % 2:
        raise ValueError('Expected two offline votes per online-rated pair')
    return offline, scores, paired, choices, coverage


def main():
    offline, scores, paired, choices, coverage = check()
    print('Coverage', dict(coverage))
    totals = sum(offline.values(), Counter())
    votes = 2 * totals['pairs']
    print('Offline votes', votes, 'valid', votes - totals['unknown'])
    for key, g in offline.items():
        print('Offline', *key, f'{preferences(g):.2%}')
    for demo, tool in sorted(DEMO):
        shares = [preferences(offline[demo, tool, level]) for level in study.NEW]
        print('Offline', demo, tool, 'mean', f'{sum(shares) / len(shares):.2%}')
    for key, g in scores.items():
        print('Online', *key, f"n={g['ratings']} mean={g['score_sum'] / g['ratings']:.2f}")
    for key, g in paired.items():
        n = g['comparisons']
        print('Online matched', *key, f"n={n} P0={g['p0_sum']/n:.3f} demo={g['demo_sum']/n:.3f}")
    for key, g in choices.items():
        n = g['lower'] + g['higher']
        print('Chose lower AI score', *key, f"{g['lower']}/{n} = {g['lower']/n:.2%}")


if __name__ == '__main__':
    main()
