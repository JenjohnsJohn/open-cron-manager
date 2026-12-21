import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import app


class TestCases(unittest.TestCase):
    @patch.dict(os.environ, {"LOCAL_MODEL": ""})
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as root:
            folder = Path(root)
            for command in ["daily export 09:00","next export 2026-01-01T10:00"]:
                result = app.run(folder, command)
            self.assertEqual(result, "2026-01-02T09:00")
            original = app.run(folder, "show")
            self.assertTrue(original)
            app.run(folder, "backup")
            (folder / app.STATE).write_text("{")
            with self.assertRaises(ValueError):
                app.run(folder, "show")
            self.assertEqual(app.run(folder, "restore"), original)
            self.assertEqual(app.run(folder, "show"), original)
            with self.assertRaises((ValueError, TypeError, KeyError)):
                app.run(folder, "unknown-command")
            self.assertEqual(app.run(folder, "show"), original)

