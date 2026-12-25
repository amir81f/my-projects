"""python3 -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.clips import Clip
from core.config import backup_config, edit_config
from core.plan import make_plan, total_length
from edit import load_projects


class CoreTest(unittest.TestCase):
    def test_settings(self):
        self.assertEqual(backup_config().minutes, 10)
        self.assertGreater(edit_config().seconds, 0)

    def test_plan(self):
        clips = [Clip(Path("a.mp4"), 20, True), Clip(Path("b.mp4"), 3, False)]
        plan = make_plan(clips, 8)
        self.assertEqual([c.end for c in plan], [8, 3])
        self.assertEqual(total_length(plan), 11)

    def test_projects(self):
        self.assertIn("gashti", load_projects())


if __name__ == "__main__":
    unittest.main()
