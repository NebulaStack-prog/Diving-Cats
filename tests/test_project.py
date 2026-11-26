import unittest
import zipfile
import json
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1] / "DiverGame.c3p"

class ProjectTests(unittest.TestCase):
    def test_archive_integrity(self):
        with zipfile.ZipFile(PROJECT) as archive:
            self.assertIsNone(archive.testzip())

    def test_project_metadata(self):
        with zipfile.ZipFile(PROJECT) as archive:
            names = [n for n in archive.namelist() if n.rsplit("/", 1)[-1] == "project.c3proj"]
            self.assertEqual(len(names), 1)
            self.assertIsInstance(json.loads(archive.read(names[0])), dict)

    def test_archive_has_content(self):
        with zipfile.ZipFile(PROJECT) as archive:
            self.assertGreater(len(archive.namelist()), 1)
