"""Validate the anonymous follow-up and reproduce paired first-draft comparisons."""
from collections import Counter
from math import sqrt
from statistics import mean, median

import check_p0 as p0
import study

DATA = p0.DATA.parent / 'stage2'
KEY = 'tool task demo_set strategy'.split()
REVIEW = p0.REVIEW + ['pass_upheld', 'fail_upheld']
FIELDS = (KEY + 'status seconds clock first_score'.split() + p0.DIMENSIONS
          + 'score100 provided_png shown_png individual_png thumbnail_png'.split()
          + 'coverage cutoff decorative_reuse'.split())


def index_rows(rows, fields, expected):
    index = {}
    for row in rows:
        if list(row) != fields or None in row.values():
            raise ValueError('Unexpected columns or incomplete row')
        key = tuple(row[k] for k in KEY)
        if key in index or key not in expected:
            raise ValueError(f'Duplicate or unexpected cell {key}')
        index[key] = row
    if set(index) != expected:
        raise ValueError(f'Missing cells {expected - set(index)}')
    return index


def check_delivery(key, row, provided):
    tool = key[0]
    seconds = float(row['seconds'])
    if row['status'] != 'ok' or not 0 < seconds <= 900:
        raise ValueError(f'Invalid delivery or duration for {key}')
    if row['cutoff'] not in ('0', '1') or row['decorative_reuse'] not in ('0', '1'):
        raise ValueError(f'Invalid flags for {key}')
    if (row['cutoff'] == '1') != (seconds == 900):
        raise ValueError(f'Cutoff disagrees with recorded time for {key}')
    shown = int(row['shown_png'])
    if int(row['provided_png']) != provided or shown != provided:
        raise ValueError(f'Unexpected demonstration coverage for {key}')
    # Individual views can overlap thumbnails. Missing counts stay unknown.
    if tool == 'T5':
        if (row['clock'], row['coverage']) != ('submission', 'reported'):
            raise ValueError(f'Invalid reporting source for {key}')
        if row['individual_png'] or row['thumbnail_png']:
            raise ValueError(f'Unverified view counts for {key}')
    else:
        if (row['clock'], row['coverage']) != ('process', 'verified'):
            raise ValueError(f'Invalid verification source for {key}')
        single, tiles = int(row['individual_png']), int(row['thumbnail_png'])
        if not max(single, tiles) <= shown <= single + tiles:
            raise ValueError(f'Inconsistent view counts for {key}')


def check_cells(measurements, reviews):
    baseline, _ = p0.check_cells(study.read(p0.DATA / 'measurements.csv'),
                                 study.read(p0.DATA / 'review.csv'))
    selected = study.promote(baseline, p0.ADOPTED)
    plan = study.read(p0.DATA / 'plan.csv')
    p0.check_plan(selected, plan)
    pages = {(r['tool'], task, r['demo_set'], r['strategy']): int(r['provided_png'])
             for r in plan for task in study.TASKS}
    scores = index_rows(measurements, FIELDS, set(pages))
    audit = index_rows(reviews, KEY + REVIEW, set(pages))
    counts = Counter()
    for key, row in scores.items():
        check_delivery(key, row, pages[key])
        parts = [int(row[d]) for d in p0.DIMENSIONS]
        if not set(parts) <= {0, 10, 20} or sum(parts) != int(row['score100']):
            raise ValueError(f'Invalid dimension scores for {key}')
        votes = {k: int(audit[key][k]) for k in REVIEW}
        if min(votes.values()) < 0 or sum(votes.values()) != 10:
            raise ValueError(f'Invalid review counts for {key}')
        stable = votes['first_only_pass'] + votes['agree_pass'] + votes['pass_upheld']
        if (stable + votes['pass_to_fail']) * 10 != int(row['first_score']):
            raise ValueError(f'First score disagrees with votes for {key}')
        if (stable + votes['fail_to_pass']) * 10 != sum(parts):
            raise ValueError(f'Final score disagrees with votes for {key}')
        counts.update(votes)
    return baseline, scores, counts


def summary(rows):
    points = [int(r['score100']) for r in rows]
    seconds = [float(r['seconds']) for r in rows]
    return dict(n=len(rows), score=mean(points), seconds=mean(seconds),
                median_s=median(seconds), passed=sum(points) // 10)


def paired(pairs):
    """Each pair is (condition, reference). Subtract before aggregating."""
    scores = [int(a['score100']) - int(b['score100']) for a, b in pairs]
    times = [float(a['seconds']) - float(b['seconds']) for a, b in pairs]
    return dict(**summary([a for a, b in pairs]), score_diff=mean(scores),
                seconds_diff=mean(times), median_seconds_diff=median(times),
                slower=sum(t > 0 for t in times), up=sum(s > 0 for s in scores),
                same=scores.count(0), down=sum(s < 0 for s in scores))


def dose_spearman(seconds):
    """Rank correlation with increasing reference size, using midranks for ties."""
    # Input order is 0, 2, 52, 107 pages (or the last three). Dose ranks are distinct.
    center = (len(seconds) - 1) / 2
    dose = [i - center for i in range(len(seconds))]
    ordered = sorted(seconds)
    ranks = {t: ordered.index(t) + (ordered.count(t) - 1) / 2 for t in ordered}
    elapsed = [ranks[t] - center for t in seconds]
    norm = sqrt(sum(x*x for x in dose) * sum(y*y for y in elapsed))
    if not norm:
        raise ValueError('Rank correlation requires variation in elapsed time')
    return sum(x*y for x, y in zip(dose, elapsed)) / norm


def timing_segments(groups):
    """Compare complete matched runs. These differences are not internal timers."""
    first = mean(p2 - p0 for p0, p2, p4, p5 in groups)
    extra = mean(p5 - p2 for p0, p2, p4, p5 in groups)
    total = mean(p5 - p0 for p0, p2, p4, p5 in groups)
    if total == 0:
        raise ValueError('Zero average time difference between P5 and P0')
    return dict(n=len(groups), first_s=first, extra_s=extra, total_s=total,
                first_share_pct=100 * first / total,
                mean_rho_all=mean(dose_spearman(g) for g in groups),
                mean_rho_with_refs=mean(dose_spearman(g[1:]) for g in groups),
                strictly_slower=sum(a < b < c < d for a, b, c, d in groups))


def comparisons(baseline, scores):
    base = {(r['tool'], r['task']): r for r in baseline}
    tools = sorted({key[0] for key in scores})
    cells = [(tool, task) for tool in tools for task in study.TASKS]
    common = {cell: base[cell] for cell in cells}
    yield 'P0', summary(list(common.values()))
    for tool in tools:
        rows = [base[tool, task] for task in study.TASKS]
        rows += [scores[tool, task, 'A', p] for task in study.TASKS for p in study.NEW]
        yield f'{tool} P0+A', summary(rows)

    # Match by tool and task, never by input order. Only T4 also ran set B.
    previous = {'P0': common}
    all_swaps = []
    main_pairs = []
    for p in study.NEW:
        current = {cell: scores[cell + ('A', p)] for cell in cells}
        main_pairs.extend((current[c], base[c]) for c in cells)
        for name, ref in previous.items():
            yield f'{p}-A vs {name}', paired([(current[c], ref[c]) for c in cells])
        previous[f'{p}-A'] = current
        restricted = [(current[c], base[c]) for c in cells if c != ('T5', 'ECO')]
        yield f'{p}-A vs P0 excluding T5/ECO', paired(restricted)
        swaps = [(scores['T4', t, 'B', p], scores['T4', t, 'A', p]) for t in study.TASKS]
        yield f'T4 {p}-B vs {p}-A', paired(swaps)
        yield f'T4 {p}-B vs P0', paired([(scores['T4', t, 'B', p], base['T4', t])
                                           for t in study.TASKS])
        all_swaps.extend(swaps)
    yield 'A vs P0', paired(main_pairs)
    for task in study.TASKS:
        yield f'{task} A vs P0', paired([(a, b) for a, b in main_pairs if a['task'] == task])
    yield 'T4 B vs A', paired(all_swaps)

    # Use set A only. Build one ordered time series per tool and task.
    order = ('P0', 'P2-A', 'P4-A', 'P5-A')
    times = {c: tuple(float(previous[p][c]['seconds']) for p in order) for c in cells}
    yield 'A timing', timing_segments(list(times.values()))
    yield 'A timing excluding T5/ECO', timing_segments(
        [series for c, series in times.items() if c != ('T5', 'ECO')])
    for tool in tools:
        yield f'{tool} P5-A vs P2-A', paired([
            (previous['P5-A'][c], previous['P2-A'][c]) for c in cells if c[0] == tool
        ])


def main():
    rows = study.read(DATA / 'measurements.csv')
    baseline, scores, counts = check_cells(rows, study.read(DATA / 'review.csv'))
    agreed = counts['agree_pass'] + counts['agree_fail']
    changed = counts['fail_to_pass'] + counts['pass_to_fail']
    disputed = changed + counts['pass_upheld'] + counts['fail_upheld']
    print('Stage 2 second-round agreement', agreed, '/', agreed + disputed,
          'third round', disputed, 'changed', changed)
    print('Stage 2 coverage', dict(Counter(r['coverage'] for r in rows)),
          'cutoff', sum(int(r['cutoff']) for r in rows),
          'decorative reuse', sum(int(r['decorative_reuse']) for r in rows))
    for label, stats in [('All', summary(baseline + rows)), ('Stage 2', summary(rows)),
                         *comparisons(baseline, scores)]:
        fields = [f'{k}={v:.6f}' if isinstance(v, float) else f'{k}={v}'
                  for k, v in stats.items()]
        print(label, *fields)


if __name__ == '__main__':
    main()
