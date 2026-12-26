"""Regression checks for the anonymized P0 publication."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import check_p0 as p0
import study


class PublishedP0(unittest.TestCase):
    def setUp(self):
        self.scores = study.read(p0.DATA / 'measurements.csv')
        self.reviews = study.read(p0.DATA / 'review.csv')
        self.plan = study.read(p0.DATA / 'plan.csv')

    def test_review_and_selection(self):
        rows, counts = p0.check_cells(self.scores, self.reviews)
        self.assertEqual([counts[k] for k in p0.REVIEW], [131, 18, 28, 2, 1])
        self.assertEqual(sum(int(r['score100']) for r in rows), 1510)
        self.assertEqual(study.promote(rows, p0.FROZEN), ['T4', 'T3', 'T2'])
        selected = study.promote(rows, p0.ADOPTED)
        self.assertEqual(selected, ['T4', 'T5', 'T3'])
        self.assertEqual(p0.check_plan(selected, self.plan), 36)

    def test_duplicate_cell(self):
        self.scores[-1] = self.scores[0]
        with self.assertRaises(ValueError):
            p0.check_cells(self.scores, self.reviews)

    def test_inconsistent_vote_change(self):
        self.reviews[0].update(first_only_pass='9', pass_to_fail='1')
        with self.assertRaises(ValueError):
            p0.check_cells(self.scores, self.reviews)

    def test_planned_is_not_completed(self):
        self.plan[0]['completed_runs'] = '1'
        with self.assertRaises(ValueError):
            p0.check_plan(['T4', 'T5', 'T3'], self.plan)
