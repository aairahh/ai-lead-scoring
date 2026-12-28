import unittest

from lead_scoring import LEADS, WEIGHTS, level_for, run


class LeadScoringTest(unittest.TestCase):
    def test_scores_and_levels(self):
        result = [(row["score"], row["level"]) for row in run(LEADS)]
        self.assertEqual(result, [(74.5, "HOT"), (48.5, "WARM"), (23, "COLD")])

    def test_repeat_and_missing_phone_are_dropped(self):
        self.assertEqual(len(LEADS), 5)
        self.assertEqual(len(run(LEADS)), 3)

    def test_weights_add_up_to_one(self):
        self.assertAlmostEqual(sum(WEIGHTS.values()), 1)

    def test_level_limits(self):
        self.assertEqual([level_for(s) for s in (60, 59.9, 40, 39.9)], ["HOT", "WARM", "WARM", "COLD"])


if __name__ == "__main__":
    unittest.main()
