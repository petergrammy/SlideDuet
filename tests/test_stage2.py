"""Regression tests for published follow-up scores and matched comparisons."""
import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import check_stage2 as stage2
import study


class PublishedStage2(unittest.TestCase):
    def setUp(self):
        self.rows = study.read(stage2.DATA / 'measurements.csv')
        self.votes = study.read(stage2.DATA / 'review.csv')

    def test_review_and_totals(self):
        base, scores, counts = stage2.check_cells(self.rows, self.votes)
        self.assertEqual([counts[k] for k in stage2.REVIEW], [252, 59, 45, 0, 1, 1, 2])
        self.assertEqual(len(scores), 36)
        self.assertEqual(stage2.summary(base + self.rows)['passed'], 463)
        for field, strategy in [('cutoff', 'P5'), ('decorative_reuse', 'P2')]:
            self.assertEqual([key for key, r in scores.items() if r[field] == '1'],
                             [('T5', 'ECO', 'A', strategy)])

    def test_matched_cells(self):
        base, scores, _ = stage2.check_cells(self.rows[::-1], self.votes)
        stats = dict(stage2.comparisons(base, scores))
        self.assertEqual(stats['P0']['n'], 9)
        for tool, passed in [('T3', 105), ('T4', 104), ('T5', 105)]:
            row = stats[f'{tool} P0+A']
            self.assertEqual((row['n'], row['passed']), (12, passed))
        for p, passed, slower in [('P2', 78, 8), ('P4', 77, 9), ('P5', 80, 9)]:
            row = stats[f'{p}-A vs P0']
            self.assertEqual((row['n'], row['passed'], row['slower']), (9, passed, slower))
            restricted = stats[f'{p}-A vs P0 excluding T5/ECO']
            self.assertEqual((restricted['n'], restricted['slower']), (8, 8))
        main = stats['A vs P0']
        self.assertEqual([main[k] for k in ('up', 'same', 'down', 'slower')], [4, 17, 6, 26])
        self.assertAlmostEqual(main['seconds_diff'], 197.890, places=3)
        self.assertEqual(stats['ECO A vs P0']['up'], 4)
        swaps = stats['T4 B vs A']
        self.assertEqual([swaps[k] for k in ('up', 'same', 'down', 'slower')], [2, 4, 3, 0])
        self.assertAlmostEqual(swaps['seconds_diff'], -112.417, places=3)

    def test_missing_or_duplicate(self):
        with self.assertRaises(ValueError):
            stage2.check_cells(self.rows[:-1], self.votes)
        self.votes[-1] = self.votes[0]
        with self.assertRaises(ValueError):
            stage2.check_cells(self.rows, self.votes)

    def test_third_round_changes_first_score(self):
        row = next(r for r in self.votes if r['pass_to_fail'] == '1')
        row.update(pass_to_fail='0', fail_upheld='1')
        with self.assertRaisesRegex(ValueError, 'First score'):
            stage2.check_cells(self.rows, self.votes)

    def test_unverified_views_must_stay_blank(self):
        row = next(r for r in self.rows if r['tool'] == 'T5')
        row['individual_png'] = '0'
        with self.assertRaisesRegex(ValueError, 'Unverified'):
            stage2.check_cells(self.rows, self.votes)

    def test_published_paired_table(self):
        root = stage2.DATA.parents[1]
        baseline = {(r['tool'], r['task']): r
                    for r in study.read(root / 'results/p0/measurements.csv')}
        expected = {tuple(r[k] for k in stage2.KEY): r for r in self.rows}
        pairs = study.read(root / 'analysis/paired.csv')
        self.assertEqual(len(pairs), 36)
        for row in pairs:
            key = tuple(row[k] for k in stage2.KEY)
            reference = baseline[key[:2]]
            sample = expected.pop(key)
            for col, name in [('score100', 'score'), ('seconds', 'seconds')]:
                actual, base = Decimal(sample[col]), Decimal(reference[col])
                self.assertEqual(Decimal(row[col]), actual)
                self.assertEqual(Decimal(row['p0_' + name]), base)
                self.assertEqual(Decimal(row[name + '_diff']), actual - base)
            for dim in stage2.p0.DIMENSIONS:
                diff = int(sample[dim]) - int(reference[dim])
                self.assertEqual(int(row[dim + '_diff']), diff)
        self.assertFalse(expected)
