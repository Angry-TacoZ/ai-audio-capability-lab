import unittest
import numpy as np
from build import collect
from compare import detect, judge, read_clip, ROOT


class Comparison(unittest.TestCase):
    def test_replay(self):
        self.assertGreaterEqual(len(collect()), 12)

    def test_failures(self):
        with self.assertRaises(ValueError):
            read_clip(ROOT / "batch-01/01.wav", "incorrect")
        for signal in (np.zeros((3, 12000)), np.tile(np.arange(12000), (3, 1))):
            with self.assertRaises(ValueError):
                detect(signal)
        key = ["middle", "low", "high"]
        self.assertEqual(judge(key, ["low"] * 3)["status"], "invalid")
        self.assertEqual(judge(key, ["unavailable"])["positions_correct"], 0)
        self.assertEqual(judge(key, key[::-1])["positions_correct"], 1)
