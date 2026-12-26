import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import level4 as study


class TwoVoicePilot(unittest.TestCase):
    def test_fixture(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(study, "ROOT", Path(tmp)/"fixture"):
            study.run("start")
            with self.assertRaises(FileExistsError):
                study.run("start")
            with self.assertRaises(ValueError):
                study.run("finish")
            for i in range(12):
                study.run("next")
                with self.assertRaises(FileExistsError):
                    study.run("next")
                study.run("answer", str(i), "unavailable")
            study.run("finish")
            rows = study.load(study.ROOT/"results.json")
            self.assertEqual(len({tuple(r["order"]) for r in rows}), 6)
            for r in rows:
                self.assertEqual(r["fft"]["prediction"], r["other"])
                self.assertEqual(r["harmonic"]["prediction"], r["order"])
                self.assertEqual(r["audio"]["status"], "unavailable")

    def test_bad_signal(self):
        order = ["middle", "high", "low"]
        other = order[::-1]
        pcm = study.synth(order, other)
        pcm[1] = 0
        with self.assertRaises(ValueError):
            study.verify(pcm, order, other)
        with self.assertRaises(ValueError):
            study.harmonic(pcm*0)


    def test_extension(self):
        import numpy as np
        order = ["low", "middle", "high"]
        for batch in range(2, 7):
            with patch.object(study, "BATCH", batch):
                other = order[::-1] if batch == 6 else order[1:] + order[:1]
                pcm = study.synth(order, other)
                study.verify(pcm, order, other)
                amps = abs(np.fft.rfft(pcm[:, :9600]))
                for i, hz in enumerate([250, 400, 650]):
                    base = int(hz/2.5)
                    whistle = int(study.OTHER[other[i]]/2.5)
                    rms = np.linalg.norm(amps[i, [base, 2*base, 3*base]])
                    self.assertAlmostEqual(20*np.log10(rms/amps[i, whistle]),
                                           {3:6,4:-6}.get(batch,0), delta=.001)
                    self.assertAlmostEqual(amps[i,2*base]/amps[i,base],
                                           .22 if batch == 5 else .65, delta=.0001)
                self.assertEqual(study.harmonic(pcm)[0], order)
