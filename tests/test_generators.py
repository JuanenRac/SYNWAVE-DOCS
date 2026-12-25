# =============================================================================
# SYNWAVE - tests/test_generators.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import make_brand  # noqa: E402
import make_manual  # noqa: E402
import make_readmes  # noqa: E402
import sync_ci_tools  # noqa: E402
from readme_src.repos import LANGUAGES, REPOS  # noqa: E402
from readme_src.ui import ENTRIES, UI  # noqa: E402
from registry import BY_NAME, REPOSITORIES  # noqa: E402


class GeneratorsTest(unittest.TestCase):
    def test_every_repository_has_its_words_in_eight_languages(self):
        self.assertEqual(set(REPOS), set(BY_NAME))
        fields = [field for words in REPOS.values() for key, field in words.items() if key != "sections"]
        sections = [text for words in REPOS.values() for pair in words.get("sections", ()) for text in pair]
        texts = fields + sections + list(UI.values()) + list(ENTRIES.values())
        for words in texts:
            self.assertEqual(set(words), set(LANGUAGES))
            self.assertTrue(all(words.values()))

    def test_banners_are_valid_and_carry_the_name(self):
        for entry in REPOSITORIES:
            root = ET.fromstring(make_brand.banner(entry))
            self.assertIn(entry["name"], [element.text for element in root.iter()])
        for text in (make_brand.icon(), make_brand.ecosystem_banner(), make_brand.family()):
            ET.fromstring(text)

    def test_every_repository_gets_the_shared_files(self):
        for entry in REPOSITORIES:
            files = sync_ci_tools.shared(entry)
            for name in ("LICENSE", ".github/workflows/ci.yml", "tools/synwave_ci_validate.py", "build-test.sh"):
                self.assertIn(name, files)


class ManualTest(unittest.TestCase):
    def test_the_eight_manuals_and_guides_are_up_to_date_and_have_the_same_shape(self):
        for document, (names, _) in make_manual.DOCUMENTS.items():
            shapes = set()
            for language, name in names.items():
                text = make_manual.manual(language, document)
                self.assertEqual((make_manual.OUTPUT / name).read_text(encoding="utf-8"), text, name)
                self.assertNotIn("@@", text)
                self.assertNotIn("{guide}", text)
                shapes.add((text.count("\n## "), text.count("\n### "), text.count("\n|"), text.count("```")))
            self.assertEqual(len(shapes), 1, (document, shapes))


class MakeReadmesRepoOptionTest(unittest.TestCase):
    def test_unknown_repository_is_refused(self):
        saved = sys.argv
        sys.argv = ["make_readmes.py", "--check", "--repo", "NO-SUCH-REPOSITORY"]
        try:
            self.assertEqual(make_readmes.main(), 2)
        finally:
            sys.argv = saved

    def test_local_tool_caches_are_left_out_of_the_repository_tree(self):
        self.assertLessEqual({".pytest_cache", ".ruff_cache", ".mypy_cache", ".venv"}, make_readmes.IGNORED)

    def test_the_architecture_text_of_every_repository_is_in_english(self):
        for entry in REPOSITORIES:
            text = make_readmes.architecture_md(entry)
            self.assertIn(REPOS[entry["name"]]["today"]["en"].replace("](docs/", "]("), text)


if __name__ == "__main__":
    unittest.main()
