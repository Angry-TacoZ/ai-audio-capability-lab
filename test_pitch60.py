import hashlib
import json
from pathlib import Path
import struct
import unittest
import wave

from lab import score


class PublishedPitchEvidence(unittest.TestCase):
    def test_batch_01(self):
        self.check_batch("batch-01", 1)

    def test_batch_02(self):
        self.check_batch("batch-02", 7)

    def check_batch(self, name, start):
        folder = Path("evidence/pitch60") / name
        rows = json.loads((folder / "results.json").read_text())
        self.assertEqual([r["trial"] for r in rows], list(range(start, start + 6)))
        previous = ""
        for row in rows:
            with self.subTest(trial=row["trial"]):
                self.assertLess(previous, row["dispatch_utc"])
                self.assertLess(row["dispatch_utc"], row["utc"])
                previous = row["utc"]
                path = folder / f"{row['trial']:02d}.wav"
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), row["sha256"])
                with wave.open(str(path), "rb") as wav:
                    self.assertEqual(wav.getparams()[:4], (1, 2, 24000, 36000))
                    for label in row["expected"]:
                        samples = struct.unpack("<9600h", wav.readframes(9600))
                        rises = sum(a <= 0 < b for a, b in zip(samples, samples[1:]))
                        hz = {"low": 300, "middle": 600, "high": 1200}[label]
                        self.assertAlmostEqual(rises / 0.4, hz, delta=2.5)
                        self.assertEqual(wav.readframes(2400), bytes(4800))
                result = score(row["expected"], row["prediction"])
                for key in ("positions_correct", "exact"):
                    self.assertEqual(result[key], row[key])
