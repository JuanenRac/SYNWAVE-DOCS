#!/usr/bin/env python3
# =============================================================================
# SYNWAVE - tools/make_manual.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Writes the user manual and the guide "create your multiplex" in docs/manual, in eight languages.

    python tools/make_manual.py            # writes the eight manuals and the eight guides
    python tools/make_manual.py --check    # exit 1 when a file differs from what would be written

The words are in tools/manual_src/<language>.md (manual) and multiplex_<language>.md (guide); the commands, the same in every language, are in tools/manual_src/commands.py.
A line `@@name@@` of a source is replaced by the block of that name, and `{guide}` by the link to the guide of the language.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_src.commands import BLOCKS  # noqa: E402

TOOLS = Path(__file__).resolve().parent
SOURCES = TOOLS / "manual_src"
OUTPUT = TOOLS.parent / "docs" / "manual"
FILE_NAME = {"en": "USER_MANUAL.md", "es": "USER_MANUAL_spa.md", "de": "USER_MANUAL_deu.md", "fr": "USER_MANUAL_fra.md",
             "it": "USER_MANUAL_ita.md", "ja": "USER_MANUAL_jpn.md", "zh": "USER_MANUAL_zho.md", "pt": "USER_MANUAL_por.md"}
GUIDE_NAME = {code: name.replace("USER_MANUAL", "CREATE_MULTIPLEX") for code, name in FILE_NAME.items()}
# document -> (file of each language, prefix of its source)
DOCUMENTS = {"manual": (FILE_NAME, ""), "guide": (GUIDE_NAME, "multiplex_")}
LANGUAGE_NAMES = {"en": "English", "es": "Español", "de": "Deutsch", "fr": "Français", "it": "Italiano", "ja": "日本語", "zh": "简体中文", "pt": "Português"}
HEADER = """<!-- =============================================================================
SYNWAVE - user documentation
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
Written by tools/make_manual.py - edit tools/manual_src, not this file.
============================================================================= -->

"""
MARKER = re.compile(r"^@@([a-z_]+)@@$", re.MULTILINE)


def manual(language: str, document: str = "manual") -> str:
    """One document in one language; a marker without a block stops the generator."""
    names, prefix = DOCUMENTS[document]
    def block(match: re.Match[str]) -> str:
        shell, lines = BLOCKS[match.group(1)]
        return f"```{shell}\n{lines.strip()}\n```"

    bar = " | ".join(f"**{LANGUAGE_NAMES[code]}**" if code == language else f"[{LANGUAGE_NAMES[code]}]({names[code]})" for code in FILE_NAME)
    source = (SOURCES / f"{prefix}{language}.md").read_text(encoding="utf-8").replace("{guide}", f"({GUIDE_NAME[language]})")
    return HEADER + bar + "\n\n" + MARKER.sub(block, source).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    stale = []
    for document, (names, _) in DOCUMENTS.items():
        for language, name in names.items():
            path, content = OUTPUT / name, manual(language, document)
            if path.is_file() and path.read_text(encoding="utf-8") == content:
                continue
            stale.append(name)
            if not check:
                OUTPUT.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        print("MANUAL=FAIL stale: " + ", ".join(stale))
        return 1
    print(f"MANUAL=PASS written={0 if check else len(stale)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
