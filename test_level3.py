"""All study writes occur in temporary fixture directories."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
from PIL import Image

import level3 as lab


class NoiseStudy(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.addCleanup(os.chdir, Path.cwd())
        for name in lab.SOURCES:
            (root / name).write_bytes(Path(name).read_bytes())
        os.chdir(root)
        lab.ROOT.mkdir(parents=True)
        mock = patch.object(lab, "revision", return_value="fixture")
        mock.start()
        self.addCleanup(mock.stop)

    def test_levels(self):
        for db in (20, 10, 0, -10, -20):
            order = ["middle", "low", "high"]
            samples, gain = lab.mix(order, db, 314)
            np.testing.assert_array_equal(samples, lab.mix(order, db, 314)[0])
            self.assertTrue(samples[:, 9600:].any())
            self.assertEqual(abs(samples).max(), 28000)
            # Independently derive residual energy using known frequencies.
            pure = np.array([gain*np.sin(2*np.pi*f*np.arange(9600)/24000)
                             for f in [600, 300, 1200]])
            noise = samples[:, :9600] - pure
            ratio = np.mean(pure**2) / np.mean(noise**2)
            self.assertAlmostEqual(10*np.log10(ratio), db, delta=.01)

    def test_lifecycle(self):
        lab.run("start", ["1"])
        for action in ["start", "finish", "answer"]:
            with self.assertRaises(ValueError):
                lab.run(action, ["1"])
        for i in range(12):
            path = Path(lab.run("next", ["1"]))
            if i < 6:
                self.assertEqual(path.stat().st_size, 72044)
            else:
                with Image.open(path) as image:
                    self.assertEqual(image.size, (640, 300))
            with self.assertRaises(FileExistsError):
                lab.run("next", ["1"])
            pred = ["low", "high", "middle"] if i < 10 else ["bad" if i == 10 else "unavailable"]
            args = ["1", str(i), *pred]
            lab.run("answer", args)
            with self.assertRaises(ValueError):
                lab.run("answer", args)
        lab.run("finish", ["1"])
        rows = lab.load(lab.ROOT / "batch-01/results.json")
        self.assertEqual(len(rows), 6)
        self.assertEqual(sum(r["audio"]["exact"] for r in rows), 1)
        self.assertEqual(sorted(r["visual"]["status"] for r in rows),
                         ["invalid", "unavailable"] + ["valid"]*4)
        self.assertEqual(lab.load(lab.STATE)[0]["status"], "complete")
        with self.assertRaises(ValueError):
            lab.run("start", ["1"])
        lab.run("start", ["2"])
        lab.run("interrupt", ["2", "operator"])
        self.assertEqual(lab.load(lab.STATE)[1]["status"], "interrupted")
        self.assertTrue((lab.ROOT / "batch-01/results.json").exists())

    def test_corruption(self):
        lab.run("start", ["1"])
        folder = lab.ROOT / "batch-01"
        for name in ["0.wav", "key.json"]:
            (folder / name).write_bytes(b"corrupt")
            with self.assertRaises(ValueError):
                lab.run("next", ["1"])
        self.assertFalse((folder / "0.start").exists())
