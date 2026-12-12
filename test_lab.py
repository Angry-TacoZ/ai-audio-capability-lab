import itertools
import json
from pathlib import Path
import struct
import tempfile
import unittest
import wave

from lab import create, render, score


class AudioTests(unittest.TestCase):
    def test_every_permutation_by_rising_zero_crossings(self):
        reference = {"low": 300, "middle": 600, "high": 1200}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "clip.wav"
            for order in itertools.permutations(reference):
                render(path, order)
                with wave.open(str(path), "rb") as wav:
                    self.assertEqual(wav.getparams()[:4], (1, 2, 24000, 36000))
                    for label in order:
                        x = struct.unpack("<9600h", wav.readframes(9600))
                        count = sum(a <= 0 < b for a, b in zip(x, x[1:]))
                        self.assertAlmostEqual(count / 0.4, reference[label], delta=2.5)
                        self.assertEqual(wav.readframes(2400), bytes(4800))

    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "trial"
            create(folder)
            before = (folder / "clip.wav").read_bytes()
            with self.assertRaises(FileExistsError):
                create(folder)
            self.assertEqual(before, (folder / "clip.wav").read_bytes())

    def test_malformed_prediction(self):
        for bad in ([], ["low"] * 3, ["a", "b", "c"]):
            with self.assertRaises(ValueError):
                score(["low", "middle", "high"], bad)

    def test_recorded_scores(self):
        data = json.loads(Path("evidence/trials.json").read_text(encoding="utf-8-sig"))
        self.assertEqual(len(data), 2)
        for row in data:
            order = [{300: "low", 600: "middle", 1200: "high"}[f] for f in row["hz"]]
            result = score(order, row["prediction"])
            for field in ("exact", "positions_correct"):
                self.assertEqual(result[field], row[field])
