import unittest
import numpy as np
from scipy.spatial.transform import Rotation

from research.orient.orient_sim import triad, angular_error_deg
from research.ebsr.event_reconstruction import simulate


class OrientTests(unittest.TestCase):
    def test_triad_recovers_noise_free_attitude(self):
        refs = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 1.0]])
        truth = Rotation.from_euler("xyz", [20, -15, 42], degrees=True).as_matrix()
        body = (truth.T @ refs.T).T
        estimate = triad(refs, body)
        self.assertLess(angular_error_deg(estimate, truth), 1e-5)

    def test_triad_rejects_parallel_vectors(self):
        refs = np.array([[1.0, 0.0, 0.0], [2.0, 0.0, 0.0]])
        with self.assertRaises(ValueError):
            triad(refs, refs)

    def test_error_is_zero_for_identical_rotations(self):
        identity = np.eye(3)
        self.assertAlmostEqual(angular_error_deg(identity, identity), 0.0, places=7)


class EventStreamTests(unittest.TestCase):
    def test_synthetic_events_are_reproducible(self):
        first = simulate(seed=11)
        second = simulate(seed=11)
        np.testing.assert_array_equal(first, second)

    def test_event_schema_and_ranges(self):
        events = simulate()
        self.assertEqual(events.shape[1], 4)
        self.assertGreater(len(events), 0)
        self.assertTrue(np.all((events[:, 0] >= 0) & (events[:, 0] < 1)))
        self.assertTrue(set(np.unique(events[:, 3])).issubset({-1.0, 1.0}))


if __name__ == "__main__":
    unittest.main()
