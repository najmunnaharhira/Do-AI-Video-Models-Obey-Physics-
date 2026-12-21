"""All test inputs are artificial."""
import unittest
from outcomes import agreement, yields, ratings, wilson


class OutcomeTests(unittest.TestCase):
    def test_denominator(self):
        rows = [dict(attempt_id=str(i), cohort="pilot", model_version="test",
                     task="F01", arm="plain", status=s)
                for i,s in enumerate(["pass","fail","provider_failure","unknown","unassessable"])]
        group, = yields(rows)
        self.assertEqual(group["usable_bounds"], [.2,.4])
        self.assertEqual(group["known_assessable"], 2)
        self.assertIsNone(group["wilson95"])
        self.assertEqual(list(yields([dict(rows[0], cohort="archival")])), [])

    def test_interval(self):
        self.assertAlmostEqual(wilson(3,3)[0], .4385, places=4)
        with self.assertRaises(ValueError):
            wilson(0,0)

    def test_kappa(self):
        self.assertIsNone(agreement([(5,5)])["linear_kappa"])
        self.assertEqual(agreement([(1,5),(5,1)])["linear_kappa"], -1)
        self.assertEqual(agreement([(1,1),(3,3)])["linear_kappa"], 1)

    def test_applicability(self):
        a = dict(attempt_id="a", blind_clip_id="x", dimension="motion",
                 rater_code="A", score="1", applicability="scored")
        b = dict(a, rater_code="B", score="", applicability="unobservable")
        group, = ratings([a,b])
        self.assertEqual(group["pairs"], 0)
        with self.assertRaises(ValueError):
            list(ratings([a,a]))
        with self.assertRaises(ValueError):
            list(ratings([a,dict(b,score="0")]))
        with self.assertRaises(ValueError):
            list(ratings([a,dict(b,attempt_id="b")]))
