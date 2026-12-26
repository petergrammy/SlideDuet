"""Recompute the published 2026-12-26 snapshot using only anonymous counts."""
from collections import Counter
from math import isfinite
from pathlib import Path
from statistics import mean, median

import study

DATA = Path(__file__).resolve().parents[1] / 'results' / 'p0'
DIMENSIONS = 'completeness correctness fidelity readability instruction_following'.split()
REVIEW = 'first_only_pass agree_pass agree_fail fail_to_pass pass_to_fail'.split()
FROZEN = ['T2', 'T3', 'T4']
ADOPTED = ['T1', 'T2', 'T3', 'T4', 'T5']
PAGES = {'A': {'P2': 2, 'P4': 52, 'P5': 107}, 'B': {'P2': 2, 'P4': 49, 'P5': 165}}


def by_task(rows, expected):
    index = {(row['tool'], row['task']): row for row in rows}
    if len(index) != len(rows) or set(index) != expected:
        raise ValueError('Duplicate, missing or unexpected P0 cell')
    return index


def check_cells(measurements, reviews):
    """Reconcile all five dimension totals with independent review counts."""
    baseline = study.plan(study.OWNERS, ['P0'])
    expected = {(r['tool'], r['task']) for r in baseline}
    scores = by_task(measurements, expected)
    audit = by_task(reviews, expected)
    counts = Counter()
    for row in baseline:
        key = row['tool'], row['task']
        score = scores[key]
        seconds = float(score['seconds'])
        if score['status'] != 'ok' or not isfinite(seconds) or not 0 < seconds <= 900:
            raise ValueError(f'Invalid delivery or duration for {key}')
        parts = [int(score[d]) for d in DIMENSIONS]
        if not set(parts) <= {0, 10, 20} or sum(parts) != int(score['score100']):
            raise ValueError(f'Invalid dimension scores for {key}')
        votes = {field: int(audit[key][field]) for field in REVIEW}
        if min(votes.values()) < 0 or sum(votes.values()) != 10:
            raise ValueError(f'Invalid review counts for {key}')
        stable = votes['first_only_pass'] + votes['agree_pass']
        if (stable + votes['pass_to_fail']) * 10 != int(score['first_score']):
            raise ValueError(f'First score disagrees with review counts for {key}')
        if (stable + votes['fail_to_pass']) * 10 != sum(parts):
            raise ValueError(f'Final score disagrees with review counts for {key}')
        counts.update(votes)
        row.update(status='ok', score100=score['score100'], seconds=score['seconds'])
    return baseline, counts


def check_plan(selected, plan):
    expected = Counter((r['tool'], r['run_id'][-1], r['strategy'])
                       for r in study.followup(selected))
    provided = {}
    for row in plan:
        group, strategy = row['demo_set'], row['strategy']
        key = row['tool'], group, strategy
        if key in provided or key not in expected:
            raise ValueError(f'Duplicate or unexpected plan cell {key}')
        if int(row['provided_png']) != PAGES[group][strategy] or row['completed_runs'] != '0':
            raise ValueError(f'Invalid inputs or completion count for {key}')
        provided[key] = int(row['planned_runs'])
    if provided != dict(expected):
        raise ValueError('Published plan does not match the selected workflows')
    return sum(provided.values())


def main():
    rows = study.read(DATA / 'measurements.csv')
    baseline, counts = check_cells(rows, study.read(DATA / 'review.csv'))
    selected = study.promote(baseline, ADOPTED)
    planned = check_plan(selected, study.read(DATA / 'plan.csv'))
    print('tool', *study.TASKS, 'mean median_seconds')
    for tool in sorted(study.OWNERS):
        group = {r['task']: r for r in rows if r['tool'] == tool}
        scores = [int(group[task]['score100']) for task in study.TASKS]
        seconds = median(float(r['seconds']) for r in group.values())
        print(tool, *scores, f'{mean(scores):.1f}', f'{seconds:.3f}')
    for task in study.TASKS:
        average = mean(int(r['score100']) for r in rows if r['task'] == task)
        print(task, f'{average:.1f}')
    for dimension in DIMENSIONS:
        print(dimension, sum(int(r[dimension]) for r in rows) // 10, '/', 2 * len(rows))
    total = sum(int(r['score100']) for r in rows)
    agreed = counts['agree_pass'] + counts['agree_fail']
    disputed = counts['fail_to_pass'] + counts['pass_to_fail']
    print('Passed', total // 10, '/', sum(counts.values()), 'mean', f'{total / len(rows):.1f}')
    print('Second-round agreement', agreed, '/', agreed + disputed, 'third round', disputed)
    print('Selected under original eligibility', *study.promote(baseline, FROZEN))
    print('Selected under adopted eligibility', *selected, 'planned', planned, 'completed', 0)


if __name__ == '__main__':
    main()
