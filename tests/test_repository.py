"""Check the installable skill and the relative links used in our guides."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "open-claw-continuous-work"


class RepositoryTest(unittest.TestCase):
    def test_single_skill(self):
        self.assertEqual(list(ROOT.rglob("SKILL.md")), [SKILL / "SKILL.md"])
        metadata = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
        self.assertIn("name: " + SKILL.name, metadata.splitlines())
        for filename in ("choose_context.py", "choose_context.ps1", "mac_panel.js", "settings.json"):
            self.assertTrue((SKILL / "scripts" / filename).is_file(), filename)

    def test_local_links(self):
        for doc in ROOT.rglob("*.md"):
            if doc.name == "OPENCLAW_CONTEXT.md":
                continue
            # The installed skill must work without the rest of the repository.
            base = SKILL if SKILL in doc.parents else ROOT
            for link in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                with self.subTest(document=str(doc.relative_to(ROOT)), link=link):
                    target = (doc.parent / unquote(url.path)).resolve() if url.path else doc
                    target.relative_to(base)
                    self.assertTrue(target.exists(), target)
                    if url.fragment:
                        content = target.read_text(encoding="utf-8")
                        headings = re.findall(r"^#+ (.+)$", content, re.MULTILINE)
                        anchors = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                   for h in headings]
                        self.assertIn(unquote(url.fragment), anchors)
