#!/usr/bin/env python3
# =============================================================================
# SYNWAVE - tools/make_readmes.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Writes the eight README files, docs/ARCHITECTURE.md and the two figures of every SYNWAVE repository.

    python tools/make_readmes.py            # writes into every repository next to this one
    python tools/make_readmes.py --check    # exit 1 when a file differs from what would be written
    python tools/make_readmes.py --repo MEDIA   # only one repository (repeat --repo for several)

The facts come from tools/registry.py and the words from tools/readme_src/. The version is read from each repository's synwave.project.json.
Run sync_ci_tools.py and make_brand.py first: the tree lists the files that are there.
"""
from __future__ import annotations

import argparse
import html
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from readme_src.maturity import BENCH, MATURITY, ON_HARDWARE  # noqa: E402
from readme_src.repos import FEATURES_STARTED, LANGUAGES, REPOS  # noqa: E402
from readme_src.shots import SHOTS, TITLE  # noqa: E402
from readme_src.tests import LABEL as TESTS_LABEL, TESTS  # noqa: E402
from readme_src.ui import ENTRIES, TARGETS, UI  # noqa: E402
from registry import CERN, OWNER, REPOSITORIES  # noqa: E402
from sync_ci_tools import commands  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
ARCHITECTURE_EXTRA = Path(__file__).resolve().parent / "readme_src" / "architecture"
FILE_NAME = {"en": "README.md", "es": "README_spa.md", "de": "README_deu.md", "fr": "README_fra.md", "it": "README_ita.md",
             "ja": "README_jpn.md", "zh": "README_zho.md", "pt": "README_por.md"}
LANGUAGE_NAMES = {"en": "English", "es": "Español", "de": "Deutsch", "fr": "Français", "it": "Italiano", "ja": "日本語", "zh": "简体中文", "pt": "Português"}
IGNORED = {".git", "node_modules", "__pycache__", "build", "dist", "target", ".gradle", ".kotlin", ".pytest_cache", ".ruff_cache", ".mypy_cache", ".venv", ".build", ".swiftpm"}
GROUPED = {
    "community": {"CODE_OF_CONDUCT.md", "CONTRIBUTING.md", "SECURITY.md", "SUPPORT.md"},
    "git_files": {".gitattributes", ".gitignore"},
    "build_files": {"CMakeLists.txt", "Cargo.toml", "Cargo.lock", "pyproject.toml", "package.json", "package-lock.json", "tsconfig.json", "vite.config.ts",
                    "Package.swift", "project.yml", "build.gradle.kts", "settings.gradle.kts", "gradle.properties", "gradlew", "gradlew.bat", "sdkconfig.defaults", ".env.example"},
}
MONO = "'Cascadia Code',Consolas,'Liberation Mono',monospace"
SANS = "'Segoe UI',Roboto,Arial,sans-serif"


def in_repository(folder: Path) -> set[str] | None:
    """The first-level names that belong to the repository: tracked, or new and not ignored. A local folder that git leaves
    out (dependencies checked out for a test, build output) has no place in the tree. None without git."""
    try:
        listed = subprocess.run(["git", "-C", str(folder), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                                capture_output=True, check=True).stdout.decode("utf-8")
    except (OSError, subprocess.SubprocessError, UnicodeDecodeError):
        return None
    return {path.split("/", 1)[0] for path in listed.split("\0") if path}


def first_level(name: str) -> list[tuple[list[str], str]]:
    """(names, key of ENTRIES) for every first-level entry, directories first, related files on one line."""
    known = in_repository(ROOT / name)
    entries = sorted((p for p in (ROOT / name).iterdir() if p.name not in IGNORED and p.suffix != ".vvp" and (known is None or p.name in known)),
                     key=lambda p: p.name.lower())
    directories = [([p.name + "/"], p.name) for p in entries if p.is_dir()]
    files = [p.name for p in entries if p.is_file()]
    readmes = [f for f in files if f.startswith("README")]
    launchers = [f for f in files if f.endswith((".sh", ".bat")) and f != "gradlew.bat"]
    rows = [(readmes, "readmes")]
    for key, names in GROUPED.items():
        rows.append(([f for f in files if f in names], key))
    rows.append((launchers, "launchers"))
    used = {f for names, _ in rows for f in names}
    rows += [([f], f) for f in files if f not in used]
    return directories + [row for row in rows if row[0]]


def chunks(names: list[str], limit: int) -> list[str]:
    lines = [names[0]]
    for name in names[1:]:
        if len(lines[-1]) + len(name) + 2 <= limit:
            lines[-1] += ", " + name
        else:
            lines.append(name)
    return lines


def tree(name: str, language: str) -> str:
    out = [f"{name}/"]
    rows = first_level(name)
    for index, (names, key) in enumerate(rows):
        last = index == len(rows) - 1
        lines = chunks(names, 58)
        out.append(f"{'└──' if last else '├──'} {lines[0]}")
        out += [f"{'    ' if last else '│   '}{line}" for line in lines[1:]]
        out.append(f"{'    ' if last else '│   '}    # {ENTRIES[key][language]}")
    return "\n".join(out)


def width(text: str, size: float, mono: bool = False) -> float:
    return sum(1.0 if ord(c) >= 0x2E80 else (0.62 if mono else 0.68 if c.isupper() else 0.56) for c in text) * size


def text(x, y, value, size, fill, family=SANS, weight="400", anchor="start", limit=None) -> str:
    if limit is not None and width(value, size, family == MONO) > limit:
        raise ValueError(f"'{value}' does not fit in {limit} px")
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">'
            f"{html.escape(value)}</text>")


def figure(w: int, h: int, title: str, parts: list[str]) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img">\n  <title>{html.escape(title)}</title>\n'
            f'  <rect width="{w}" height="{h}" rx="8" fill="#0B0B0D"/>\n  <rect x="8" y="8" width="{w - 16}" height="{h - 16}" rx="6" fill="none" stroke="#5E656E"/>\n  '
            + "\n  ".join(parts) + "\n</svg>\n")


def architecture_svg(entry: dict) -> str:
    parts = [text(500, 40, "ARCHITECTURE", 14, "#FF2A3C", weight="700", anchor="middle")]
    for index, (title, subtitle) in enumerate(entry["flow"]):
        x = 30 + index * 335
        own = title == entry["name"]
        parts.append(f'<rect x="{x}" y="66" width="270" height="92" rx="10" fill="#16171A" stroke="{"#D90429" if own else "#5E656E"}" stroke-width="{2 if own else 1}"/>')
        parts.append(text(x + 135, 106, title, 16, "#FFFFFF", weight="700", anchor="middle", limit=258))
        parts.append(text(x + 135, 132, subtitle, 13, "#9BA1A8", anchor="middle", limit=258))
        if index < len(entry["flow"]) - 1:
            parts.append(f'<path d="M{x + 270} 112 H{x + 335}" stroke="#FF2A3C" stroke-width="2" stroke-dasharray="8 6">'
                         '<animate attributeName="stroke-dashoffset" values="28;0" dur="1.6s" repeatCount="indefinite"/></path>')
            parts.append(f'<path d="M{x + 325} 105 L{x + 335} 112 L{x + 325} 119" fill="none" stroke="#FF2A3C" stroke-width="2"/>')
    return figure(1000, 190, f"Architecture of {entry['name']}", parts)


def structure_svg(name: str) -> str:
    parts, y = [], 76
    for names, key in first_level(name):
        lines = chunks(names, 52)
        height = 18 * len(lines) + 14
        parts.append(f'<rect x="28" y="{y}" width="944" height="{height}" rx="6" fill="#16171A"/>')
        parts.append(f'<rect x="28" y="{y}" width="3" height="{height}" fill="#D90429"/>')
        for index, line in enumerate(lines):
            parts.append(text(44, y + 21 + 18 * index, line, 13, "#FFFFFF", MONO, limit=480))
        parts.append(text(560, y + 21, ENTRIES[key]["en"], 13, "#D8DDE4", limit=400))
        y += height + 6
    parts.insert(0, text(500, 46, f"{name} / REPOSITORY STRUCTURE", 14, "#FF2A3C", weight="700", anchor="middle"))
    return figure(1000, y + 18, f"Repository structure of {name}", parts)


def badge(label: str, value: str, colour: str) -> str:
    def part(s: str) -> str:
        return s.replace("-", "--").replace(" ", "%20").replace("+", "%2B")

    return f'  <img src="https://img.shields.io/badge/{part(label)}-{part(value)}-{colour}.svg" alt="{label}: {value}">'


AUTHOR_HEAD = """<!-- =============================================================================
{name}
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
{license} - see LICENSE
============================================================================= -->

"""


FAMILY_INTRO = {'en': '**SYNWAVE** is made of independent repositories. Each one has its own version, its own tests and its own README; this is the whole family:', 'es': '**SYNWAVE** está formado por repositorios independientes. Cada uno tiene su versión, sus pruebas y su README; esta es la familia completa:', 'de': '**SYNWAVE** besteht aus unabhängigen Repositorys. Jedes hat seine eigene Version, eigene Tests und ein eigenes README; das ist die ganze Familie:', 'fr': '**SYNWAVE** est composé de dépôts indépendants. Chacun a sa version, ses tests et son README ; voici toute la famille :', 'it': "**SYNWAVE** è formato da repository indipendenti. Ognuno ha la sua versione, i suoi test e il suo README; questa è l'intera famiglia:", 'ja': '**SYNWAVE** は独立したリポジトリで構成されています。それぞれに固有のバージョン、テスト、README があります。全体は次のとおりです。', 'zh': '**SYNWAVE** 由相互独立的仓库组成。每个仓库有自己的版本、测试和 README，完整列表如下：', 'pt': '**SYNWAVE** é composto por repositórios independentes. Cada um tem a sua versão, os seus testes e o seu README; esta é a família completa:'}
THIS_REPO = {'en': 'this repository', 'es': 'este repositorio', 'de': 'dieses Repository', 'fr': 'ce dépôt', 'it': 'questo repository', 'ja': 'このリポジトリ', 'zh': '本仓库', 'pt': 'este repositório'}
AUTHOR = {"en": "Author", "es": "Autor", "de": "Autor", "fr": "Auteur", "it": "Autore", "ja": "作者", "zh": "作者", "pt": "Autor"}


def readme(entry: dict, language: str, version: str, maturity: str = "scaffolding", evidence: str = "none") -> str:
    name, words = entry["name"], REPOS[entry["name"]]
    on_hardware = evidence in ON_HARDWARE

    def ui(key: str) -> str:
        return UI[key][language]

    bar = " |\n".join(f"  <b>{LANGUAGE_NAMES[code]}</b>" if code == language else f'  <a href="{FILE_NAME[code]}">{LANGUAGE_NAMES[code]}</a>' for code in LANGUAGES)
    license_label = "CERN--OHL--S" if entry["license"] == CERN else entry["license"]
    badges = "\n".join((
        f'  <img src="https://img.shields.io/badge/License-{"CERN--OHL--S%202.0" if entry["license"] == CERN else "GPL%203.0--or--later"}-D90429.svg" alt="{entry["license"]}">',
        badge("Language", entry["technologies"][0], "5E656E"),
        badge("Version", version, "D90429"),
        badge("Maturity", maturity, "0B0B0D"),
    ))
    del license_label
    build, test = commands(entry)
    run = "\n".join(["python tools/synwave_ci_validate.py", *build, *test])
    family = "\n".join(
        (f"* **{other['name']}** ({THIS_REPO[language]})" if other["name"] == name else f"* **[{other['name']}](https://github.com/{OWNER}/{other['name']})**")
        + f" - {REPOS[other['name']]['what'][language]}" for other in REPOSITORIES)
    related = FAMILY_INTRO[language] + "\n\n" + family
    sections = "".join(f"### {heading[language]}\n\n{body[language]}\n\n" for heading, body in words.get("sections", ()))
    status = "\n".join((f"| {ui('item')} | {ui('state')} |", "|---|---|", f"| {ui('row_skeleton')} | 🟡 |", f"| {ui('row_features')} | {'🟡' if name in FEATURES_STARTED else '💡'} |",f"| {ui('row_hardware')} | {'🟡' if on_hardware else '🔴'} |"))
    glance = "\n".join(("| | |", "|---|---|", f"| {ui('version')} | `{version}` |", f"| {ui('maturity')} | {MATURITY[maturity][language]} |",
                        f"| {ui('stack')} | {entry['stack']} |", f"| {ui('runs')} | {TARGETS[entry['deployment_target']][language]} |", f"| {ui('license')} | {entry['license']} |"))
    if name in TESTS:
        glance += f"\n| {TESTS_LABEL[language]} | {TESTS[name][0]} ({TESTS[name][1]}) |"
    honesty = BENCH[name][language] if on_hardware else ui('honesty_text')
    return f"""<p align="center">
  <img src="images/SYNWAVE_BANNER.svg" alt="{name} banner" width="100%">
</p>

# {name}

<p align="center">
{bar}
</p>

**{words['what'][language]}**

<p align="center">
{badges}
</p>

---

**{ui('honesty')}:** {honesty}

---

## 📋 {ui('glance')}

{glance}

## 📡 {ui('about')}

{words['what'][language]}

{ui('scope')}

## 🧩 {ui('architecture')}

<p align="center">
  <img src="images/architecture.svg" alt="{ui('architecture')}" width="100%">
</p>

{words['fit'][language]}

{sections}## 🔧 {ui('today')}

{words['today'][language]}

{screenshots(name, language)}## 📊 {ui('status')}

{status}

{ui('legend')}

## 📂 {ui('structure')}

```text
{tree(name, language)}
```

<p align="center">
  <img src="images/repository-structure.svg" alt="{ui('structure')}" width="100%">
</p>

## 🚀 {ui('start')}

{ui('start_text')}

```bash
{run}
```

## 🛡️ {ui('safety')}

{ui('safety_text')}

## 🔗 {ui('related')}

{related}

## 👤 {AUTHOR[language]}

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 📄 {ui('license')}

{ui('see')} [LICENSE](LICENSE) ({entry['license']}).
"""


def screenshots(name: str, language: str) -> str:
    """The screenshots section of a repository; empty when it has none. An image listed but not on disk is an error."""
    words = SHOTS.get(name)
    if words is None:
        return ""
    out = [f"## 📸 {TITLE[language]}", "", words["note"][language], ""]
    for file, size, caption in words["shots"]:
        if not (ROOT / name / "docs" / "screenshots" / file).is_file():
            raise FileNotFoundError(f"{name}: docs/screenshots/{file} is listed in readme_src/shots.py and is not there")
        out += ['<p align="center">', f'  <img src="docs/screenshots/{file}" alt="{html.escape(caption[language])}" width="{size}">', "  <br>",
                f"  <sub>{html.escape(caption[language], quote=False)}</sub>", "</p>", ""]
    return "\n".join(out) + "\n"


def architecture_md(entry: dict) -> str:
    words = REPOS[entry["name"]]
    flow = " -> ".join(f"{title} ({subtitle})" for title, subtitle in entry["flow"])
    sections = "".join(f"## {heading['en']}\n\n{body['en']}\n\n" for heading, body in words.get("sections", ()))
    # further English sections of this page only, kept apart from the words of the READMEs
    extra = ARCHITECTURE_EXTRA / f"{entry['name']}.md"
    sections += extra.read_text(encoding="utf-8") + "\n" if extra.is_file() else ""
    page = (f"# {entry['name']} architecture\n\n{words['what']['en']}\n\n{words['fit']['en']}\n\nFlow: {flow}.\n\n{sections}## Today\n\n{words['today']['en']}\n\n"
            "![Architecture](../images/architecture.svg)\n")
    # the words are shared with the README files, whose links start at the root; this page is already inside docs/
    return page.replace("](docs/", "](")


def assets() -> dict[Path, str]:
    out: dict[Path, str] = {}
    for entry in REPOSITORIES:
        folder = ROOT / entry["name"]
        manifest = json.loads((folder / "synwave.project.json").read_text(encoding="utf-8"))
        version = manifest["version"]
        # the figures and the documentation must be on disk before the tree of the README is listed
        for path, content in ((folder / "images" / "architecture.svg", architecture_svg(entry)), (folder / "docs" / "ARCHITECTURE.md", architecture_md(entry))):
            out[path] = content
            if not path.is_file():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8", newline="\n")
        for language in LANGUAGES:
            path = folder / FILE_NAME[language]
            if not path.is_file():
                path.write_text("", encoding="utf-8")
        out[folder / "images" / "repository-structure.svg"] = structure_svg(entry["name"])
        for language in LANGUAGES:
            out[folder / FILE_NAME[language]] = AUTHOR_HEAD.format(name=entry["name"], license=entry["license"]) + readme(entry, language, version, manifest["maturity"], manifest["evidence"])
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--repo", action="append", default=[], help="only this repository (SYNWAVE-X or X); repeat for several")
    arguments = parser.parse_args()
    check = arguments.check
    wanted = {name if name.startswith("SYNWAVE-") else "SYNWAVE-" + name for name in arguments.repo}
    unknown = wanted - {entry["name"] for entry in REPOSITORIES}
    if unknown:
        print("READMES=FAIL unknown repository " + ", ".join(sorted(unknown)))
        return 2
    stale = []
    for path, content in assets().items():
        if wanted and path.relative_to(ROOT).parts[0] not in wanted:
            continue
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            continue
        stale.append(path.relative_to(ROOT).as_posix())
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        print(f"READMES=FAIL {len(stale)} stale: " + ", ".join(stale[:8]))
        return 1
    print(f"READMES=PASS written={0 if check else len(stale)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
