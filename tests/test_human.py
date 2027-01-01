"""Regression checks for aggregate human evaluation tables."""
import sys
import unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import check_human as human


class HumanEvaluation(unittest.TestCase):
    def setUp(self):
        self.offline, self.scores, self.paired, self.choices, self.coverage = human.check()

    def test_offline_counts_and_preferences(self):
        total = sum(self.offline.values(), Counter())
        self.assertEqual([total[k] for k in ('pairs', 'win', 'tie', 'loss', 'unknown')],
                         [51, 33, 10, 58, 1])
        for tool, expected in [('T3', 2/3), ('T4', 1/6), ('T5', 11/36)]:
            shares = [human.preferences(g) for (d, t, p), g in self.offline.items()
                      if d == 'A' and t == tool]
            self.assertAlmostEqual(sum(shares) / len(shares), expected)

    def test_unknown_vote_does_not_downweight_a_task(self):
        group = self.offline['P0', 'T2', 'P0']
        self.assertEqual(human.preferences(group), 1/6)
        # Pooling the five valid votes would give 1/5.
        group['preference_sum'] = 3/5
        with self.assertRaisesRegex(ValueError, 'pair preferences'):
            human.preferences(group)

    def test_online_scores(self):
        total = sum(self.scores.values(), Counter())
        self.assertEqual((total['ratings'], total['score_sum']), (82, 5385))
        self.assertEqual(self.scores[('T5',)], dict(ratings=24, score_sum=1705))
        self.assertEqual(self.paired['A', 'T3'], dict(comparisons=8, p0_sum=585, demo_sum=490))
        self.assertEqual(self.paired['A', 'T4'], dict(comparisons=8, p0_sum=540, demo_sum=420))
        self.assertEqual(self.paired['A', 'T5'], dict(comparisons=11, p0_sum=930, demo_sum=625))
        self.assertEqual(self.paired['B', 'T4'], dict(comparisons=4, p0_sum=250, demo_sum=270))

    def test_distinct_denominators(self):
        self.assertEqual(self.coverage, dict(offline_forms=20, online_forms=8,
                         single_rated_pairs=29, double_rated_pairs=6, opposite_directions=4))
        self.assertEqual(self.choices['online', 'all'],
                         dict(total=41, tie=4, unknown=0, equal_score=5, lower=24, higher=8))
        self.assertEqual(self.choices['offline', 'all'],
                         dict(total=70, tie=6, unknown=0, equal_score=12, lower=20, higher=32))
        for task, lower, higher in [('ACA', 6, 6), ('ECO', 9, 1), ('EDU', 9, 1)]:
            group = self.choices['online', task]
            self.assertEqual((group['lower'], group['higher']), (lower, higher))


if __name__ == '__main__':
    unittest.main()
