import unittest

from lead_simulation import WEIGHTS, accuracy, average_wait, classify, score, simulate


class SimulationTest(unittest.TestCase):
    def test_weights_add_to_one(self):
        self.assertAlmostEqual(sum(WEIGHTS.values()), 1.0)

    def test_worked_example(self):
        clues = {"budget": 80, "urgency": 90, "fit": 70, "engagement": 60, "intent": 50}
        self.assertAlmostEqual(score(clues), 74.5)
        self.assertEqual(classify(74.5), "HOT")

    def test_class_limits(self):
        self.assertEqual([classify(x) for x in (60, 59.9, 40, 39.9)], ["HOT", "WARM", "WARM", "COLD"])

    def test_no_error_means_no_mistakes(self):
        self.assertEqual(accuracy(simulate(2_000, error=0)), 1.0)

    def test_more_error_means_more_mistakes(self):
        self.assertGreater(accuracy(simulate(error=4)), accuracy(simulate(error=8)))

    def test_queue(self):
        self.assertAlmostEqual(average_wait(330), 30.0)
        self.assertEqual(average_wait(450), float("inf"))


if __name__ == "__main__":
    unittest.main()
