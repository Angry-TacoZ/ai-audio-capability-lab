import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import patch

import capture_windows as capture


class Segments(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "clips"

    @unittest.skipUnless(shutil.which("ffmpeg"), "FFmpeg required")
    def test_chunk_is_ready_before_source_finishes(self):
        def blocks():
            for i in range(41):
                if i == 20:
                    self.assertTrue((self.folder / "clip-001.wav").exists())
                value = 1000 * (1 + i // 20)
                yield 48000, 2, struct.pack("<hh", value, value) * 48000

        capture.save(blocks(), self.folder)
        files = sorted(self.folder.iterdir())
        self.assertEqual(len(files), 3)
        for i, path in enumerate(files):
            with wave.open(str(path)) as src:
                self.assertEqual(src.getparams()[:4], (1, 2, 16000, [320000, 320000, 16000][i]))
                src.setpos(8000)
                self.assertAlmostEqual(struct.unpack("<h", src.readframes(1))[0],
                                       1000 * (i + 1), delta=2)

    @unittest.skipUnless(shutil.which("ffmpeg"), "FFmpeg required")
    def test_wav_replay_exact_boundary(self):
        path = self.folder.with_suffix(".wav")
        with wave.open(str(path), "wb") as out:
            out.setparams((1, 2, 16000, 0, "NONE", ""))
            out.writeframes(b"\x00\x01" * 320000)
        capture.save(capture.replay(path), self.folder)
        self.assertEqual(len(list(self.folder.iterdir())), 1)

    def test_no_live_capture_without_confirmation(self):
        result = subprocess.run([sys.executable, "capture_windows.py", "--seconds", "1"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("--confirm-speaker-capture", result.stderr)

    def test_silence_and_existing_folder(self):
        with self.assertRaisesRegex(ValueError, "nonzero"):
            capture.save([(16000, 1, bytes(32000))], self.folder)
        with self.assertRaises(FileExistsError):
            capture.save([], self.folder)

    def test_failed_conversion_publishes_no_clip(self):
        with patch.object(capture.subprocess, "run", side_effect=OSError("encoder failed")):
            with self.assertRaisesRegex(OSError, "encoder failed"):
                capture.save([(16000, 1, b"\x00\x01" * 16000)], self.folder)
        self.assertEqual(list(self.folder.iterdir()), [])
