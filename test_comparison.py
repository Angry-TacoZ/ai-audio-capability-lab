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

    def test_close_pitches(self):
        import itertools
        rows = collect(True)
        hz = {"low": 580, "middle": 600, "high": 620}
        self.assertEqual({tuple(r["audio"]["expected"]) for r in rows},
                         set(itertools.permutations(hz)))
        for r in rows:
            path = ROOT.parent / "level2" / f"{r['trial']:02}.wav"
            samples = read_clip(path, r["sha256"])
            for block, label in zip(samples, r["audio"]["expected"]):
                rises = np.count_nonzero((block[:9599] <= 0) & (block[1:9600] > 0))
                self.assertEqual(rises / 0.4, hz[label])
                self.assertFalse(block[9600:].any())
        for name, exact, positions in [("audio", 1, 6), ("visual", 6, 18), ("dsp", 6, 18)]:
            self.assertEqual(sum(r[name]["exact"] for r in rows), exact)
            self.assertEqual(sum(r[name]["positions_correct"] for r in rows), positions)

    def test_shifted_ranges(self):
        for batch, center in [(3, 500), (4, 800)]:
            rows = collect(True, batch)
            self.assertEqual(len({tuple(r["dsp"]["peaks"]) for r in rows}), 6)
            for r in rows:
                path = ROOT.parent / f"level2-batch-{batch:02}" / f"{r['trial']:02}.wav"
                samples = read_clip(path, r["sha256"])
                rises = ((samples[:, :9599] <= 0) & (samples[:, 1:9600] > 0)).sum(axis=1)
                self.assertEqual(sorted(rises / 0.4), [center-20, center, center+20])
                self.assertEqual(list(rises / 0.4), r["dsp"]["peaks"])
                self.assertFalse(samples[:, 9600:].any())
