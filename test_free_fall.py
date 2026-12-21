import unittest
import numpy as np
from free_fall import impact_time, simulate


class TestFreeFall(unittest.TestCase):
    def test_drop_from_15_metres(self):
        self.assertAlmostEqual(impact_time(15, 0, 9.81),
                               np.sqrt(30 / 9.81), places=7)

    def test_initial_conditions_and_impact(self):
        t, h, v, a = simulate(15, 0, 9.81)
        self.assertAlmostEqual(h[0], 15.0)
        self.assertAlmostEqual(v[0], 0.0)
        self.assertAlmostEqual(a[0], -9.81)
        self.assertAlmostEqual(h[-1], 0.0)

    def test_upward_initial_velocity(self):
        t, h, v, a = simulate(10, 5, 9.81)
        self.assertGreater(t[-1], 0)
        self.assertAlmostEqual(h[-1], 0.0)

    def test_invalid_gravity(self):
        with self.assertRaises(ValueError):
            simulate(10, 0, 0)


if __name__ == "__main__":
    unittest.main()
