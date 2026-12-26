from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import unittest
import numpy as np
import level5 as s


class TransitionTests(unittest.TestCase):
    def test_boundaries(self):
        plain=s.render("none",2,42).reshape(12,-1)
        np.testing.assert_array_equal(plain[:4],plain[4:8])
        for kind in s.KINDS:
            for at in (2,4):
                pcm=s.render(kind,at,42)
                beats=pcm.reshape(12,-1)
                first=int(at*2)-(4 if kind=="drop" else 0)
                relative=np.array([np.corrcoef(a,b)[0,1] for a,b in zip(plain,beats)])
                self.assertTrue((relative[:first]>.999).all())
                self.assertLess(relative[first],.999)
                label,t=s.detector(pcm)
                self.assertIn(label, s.KINDS+["none"])

    def test_scoring(self):
        item=dict(kind="tempo",at=3)
        self.assertTrue(s.grade(item,"tempo",2.5)["success"])
        self.assertFalse(s.grade(item,"tempo",2)["success"])
        self.assertEqual(s.grade(item,"unknown",2)["status"],"invalid")
        self.assertEqual(s.grade(item,"unavailable",None)["status"],"unavailable")
        self.assertTrue(s.grade(dict(kind="none",at=None),"none",None)["success"])

    def test_lock(self):
        with TemporaryDirectory() as d, patch.object(s,"ROOT",Path(d)/"fixture"):
            s.prepare()
            with self.assertRaises(ValueError):
                s.run("finish",1)
            for i in range(12):
                path=Path(s.run("next",1))
                if i<6:
                    self.assertEqual(path.stat().st_size,144044)
                with self.assertRaises(FileExistsError):
                    s.run("next",1)
                s.run("answer",1,str(i),"none","-","fixture")
            s.run("finish",1)
            self.assertEqual(len(s.load(s.ROOT/"batch-01/results.json")),6)
