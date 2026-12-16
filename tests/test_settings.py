"""Offline checks. Use a private temporary folder for every preference file."""
import importlib.util
from itertools import product
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "open-claw-continuous-work" / "scripts"
spec = importlib.util.spec_from_file_location("chooser", SCRIPTS / "choose_context.py")
chooser = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chooser)


class SettingsTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "测试 settings" / "preferences.json"
        override = patch.object(chooser, "PREFS", self.path)
        override.start()
        self.addCleanup(override.stop)

    def test_labels_and_all_combinations(self):
        groups = [chooser.PANEL[k] for k in chooser.FIELDS]
        for lang in ("zh", "en"):
            self.assertEqual(len(chooser.PANEL[lang]["questions"]), 4)
            for key in chooser.FIELDS:
                self.assertEqual(len(chooser.PANEL[key]), len(chooser.PANEL[lang][key]))
        for combo in product(*(range(len(x)) for x in groups)):
            for remember in (False, True):
                self.path.unlink(missing_ok=True)
                answer = chooser.consume(dict(indices=combo, remember=remember))
                values = [g[i] for g, i in zip(groups, combo)]
                self.assertEqual([answer[k] for k in chooser.FIELDS], values)
                expected = "needs_input" if "custom" in values else "selected"
                if "check" in values:
                    expected = "check_requested"
                self.assertEqual(answer["status"], expected)
                self.assertEqual(self.path.exists(), remember and expected == "selected")
                if self.path.exists():
                    saved = chooser.read_saved()
                    self.assertEqual(saved["minutes"], 60 if values[-1] == "hour" else 0)
                    self.assertEqual([saved[k] for k in chooser.FIELDS], values)

    def test_inspect_without_overwriting_existing_choice(self):
        chooser.consume(dict(indices=[1, 2, 2, 0], remember=True))
        before = self.path.read_bytes()
        for state in ("available", "unavailable", "unknown"):
            for lang in ("zh", "en"):
                view = chooser.panel_text(lang, state, chooser.read_saved())
                self.assertIn(view["capability"][state], view["questions"][1])
                self.assertEqual(view["initial"], [1, 2, 2, 0])
            result = chooser.consume(dict(indices=[2, 4, 1, 2], remember=True), handoff=state)
            self.assertEqual(result["status"], "check_requested")
            self.assertEqual(result["handoff"], state)
            self.assertEqual(self.path.read_bytes(), before)

    def test_restore_edit_cancel_reset(self):
        from argparse import Namespace
        chooser.consume(dict(indices=[0, 0, 0, 0], remember=True))
        before = self.path.read_bytes()
        self.assertEqual(chooser.handle(Namespace(action="choose"))["source"], "saved")
        self.assertEqual(chooser.consume(None)["status"], "cancelled")
        chooser.consume(dict(indices=[2, 1, 3, 1], remember=True), preview=True)
        chooser.consume(dict(indices=[2, 1, 3, 1], remember=False))
        self.assertEqual(self.path.read_bytes(), before)
        chooser.consume(dict(indices=[2, 1, 3, 1], remember=True))
        self.assertEqual(chooser.read_saved()["work"], "stages")
        chooser.handle(Namespace(action="reset"))
        self.assertEqual(chooser.handle(Namespace(action="read"))["status"], "unset")

    def test_limits_and_bad_data(self):
        settings = dict(work="auto", mode="manual", report="30m", time="minutes",
                        save_at=50, compact_at=70, after=2, minutes=45)
        chooser.save(settings)
        self.assertEqual(chooser.read_saved(), settings)
        for invalid in ({"save_at":70}, {"compact_at":85}, {"minutes":0}, {"after":False},
                        {"mode":"check"}, {"mode":"custom"}, {"time":"hour"}, {"task":"private"}, {"report":"typo"}):
            bad = dict(settings, **invalid)
            with self.assertRaises(ValueError):
                chooser.save(bad)
            self.path.write_text(json.dumps(bad))
            self.assertIsNone(chooser.read_saved())
        self.path.write_text("{bad json")
        self.assertIsNone(chooser.read_saved())
        with self.assertRaises(ValueError):
            chooser.consume(dict(indices=[-1, 0, 0, 0], remember=True))


if __name__ == "__main__":
    unittest.main()
