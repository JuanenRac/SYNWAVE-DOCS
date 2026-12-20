#!/usr/bin/env python3
# =============================================================================
# SYNWAVE - tools/sync_ci_tools.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Writes the files every SYNWAVE repository shares: validator, workflows, community files, licence and launchers.

    python tools/sync_ci_tools.py            # writes them into every repository next to this one
    python tools/sync_ci_tools.py --check    # exit 1 when a shared file differs

Edit a shared file here, never in the copies. The code, the manifest and the change history of a repository are not touched.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import BY_NAME, CERN, REPOSITORIES  # noqa: E402

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent.parent

CHECKOUT = "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1"
SETUP_PYTHON = "actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0"
SETUP_NODE = "actions/setup-node@8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce # v7.2.0"
SETUP_JAVA = "actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880 # v6.3.0"
CODEQL_INIT = "github/codeql-action/init@819595899d1cfe1cc8699600736abce75d59edb3 # v4"
CODEQL_ANALYZE = "github/codeql-action/analyze@819595899d1cfe1cc8699600736abce75d59edb3 # v4"
ZIZMOR = "JuanenRac/JuanenRac/.github/workflows/zizmor.yml@4552158e2195748d66a5cc81d0ff6f12ad039935 # main"
# the SYNWAVE-SERVER commit that Studio is checked against; move it when the API changes
STUDIO_SERVER_REF = "b327dfaa1bda8a24ea5dcc0bd2e9479fdb16e383"

HEADER = """# =============================================================================
# SYNWAVE - {title}
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# {license} - see LICENSE
# =============================================================================
# Written by SYNWAVE-DOCS/tools/sync_ci_tools.py - do not edit this copy.
"""

# (build commands, test commands) of each kind of repository; {name} is the repository
CPP = (["cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug", "cmake --build build --config Debug"], ["ctest --test-dir build -C Debug --output-on-failure"])
UNITTEST = "python -m unittest discover -s tests -v"
COMMANDS = {
    "python": (["python -m compileall -q tools tests"], [UNITTEST]),
    "updater": (['python -m pip install -e ".[dev]"'], ["python -m pytest tests -q"]),
    "node-server": (["npm ci", "npm run typecheck", "npm run build"], ["npm test"]),
    "node-web": (["npm ci", "npm run typecheck", "npm run build"], ["npm test"]),
    "sdk": (["npm --prefix typescript ci", "npm --prefix typescript run typecheck"], [UNITTEST, "npm --prefix typescript test"]),
    "cpp": CPP,
    "cpp-python": (CPP[0], CPP[1] + [UNITTEST]),
    "idf": (["cmake -S tests -B build -DCMAKE_BUILD_TYPE=Debug", "cmake --build build --config Debug"], CPP[1]),
    "rust": (["cargo fmt --check", "cargo clippy --all-targets -- -D warnings", "cargo build"], ["cargo test"]),
    "fpga": (["iverilog -g2012 -Wall -o tx_guard_tb.vvp rtl/synwave_tx_guard.sv tb/synwave_tx_guard_tb.sv"], ["vvp -N tx_guard_tb.vvp"]),
    "android": (["./gradlew :app:assembleDebug"], ["./gradlew :app:testDebugUnitTest"]),
    "watch": (["./gradlew -PsynwaveWear :wear:assembleDebug"], ["./gradlew test"]),
}
RUN = {"SYNWAVE-SERVER": "npm start", "SYNWAVE-STUDIO": "npm run dev", "SYNWAVE-TOOLS": "python -m synwave_tools ..", "SYNWAVE-TEST": "python -m synwave_sim"}
# repositories whose Python package lives under src/
SRC_PATH = {"SYNWAVE-CORE", "SYNWAVE-TOOLS", "SYNWAVE-TEST", "SYNWAVE-SDK"}
PYTHON_PATH = {"SYNWAVE-SDK": "python/src"}


def commands(entry: dict) -> tuple[list[str], list[str]]:
    return COMMANDS[entry["ci"]]


def python_path(entry: dict) -> str | None:
    return PYTHON_PATH.get(entry["name"], "src") if entry["name"] in SRC_PATH else None


def sh(entry: dict, lines: list[str]) -> str:
    out = ["#!/usr/bin/env bash", f"# {entry['name']}. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. {entry['license']}.", "set -euo pipefail", 'cd "$(dirname "${BASH_SOURCE[0]}")"']
    if python_path(entry):
        out.append(f'export PYTHONPATH="$PWD/{python_path(entry)}"')
    return "\n".join(out + lines) + "\n"


def bat(entry: dict, lines: list[str]) -> str:
    out = ["@echo off", f"REM {entry['name']} - written by SYNWAVE-DOCS/tools/sync_ci_tools.py", "REM Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>", 'cd /d "%~dp0"']
    if python_path(entry):
        out.append(f'set "PYTHONPATH=%~dp0{python_path(entry).replace("/", chr(92))}"')
    for line in lines:
        line = line.replace("./gradlew", "call gradlew.bat")
        if line.startswith("npm"):
            line = "call " + line
        out += [line, "if errorlevel 1 exit /b 1"]
    return "\n".join(out) + "\n"


def ci_yaml(entry: dict) -> str:
    kind = entry["ci"]
    build, test = commands(entry)
    steps = [f"""      - name: Check out repository
        uses: {CHECKOUT}
        with:
          persist-credentials: false
"""]
    if kind in ("python", "cpp-python", "sdk"):
        steps.append(f"""      - name: Set up Python
        uses: {SETUP_PYTHON}
        with:
          python-version: "3.11"
""")
    if kind in ("node-server", "node-web", "sdk"):
        steps.append(f"""      - name: Set up Node.js
        uses: {SETUP_NODE}
        with:
          node-version: "22"
""")
    if kind in ("android", "watch"):
        steps.append(f"""      - name: Set up Java
        uses: {SETUP_JAVA}
        with:
          distribution: temurin
          java-version: "21"
""")
    if kind == "fpga":
        steps.append("""      - name: Install the simulator
        run: |
          sudo apt-get update
          sudo apt-get install --yes iverilog
""")
    env = f"        env:\n          PYTHONPATH: {python_path(entry)}\n" if python_path(entry) else ""
    for title, lines in (("Build", build), ("Test", test)):
        steps.append(f"      - name: {title}\n        run: |\n" + "".join(f"          {line}\n" for line in lines) + env)
    text = HEADER.format(title="CI baseline", license=entry["license"]) + f"""
name: SYNWAVE CI

on:
  push:
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: ${{{{ github.workflow }}}}-${{{{ github.ref }}}}
  cancel-in-progress: ${{{{ github.ref != 'refs/heads/main' }}}}

jobs:
  baseline:
    name: Validate manifest and documents
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - name: Check out repository
        uses: {CHECKOUT}
        with:
          persist-credentials: false
      - name: Set up Python
        uses: {SETUP_PYTHON}
        with:
          python-version: "3.11"
      - name: Validate
        run: python tools/synwave_ci_validate.py

  build-test:
    name: Build and test
    runs-on: ubuntu-24.04
    timeout-minutes: 30
    steps:
""" + "\n".join(steps)
    if entry["name"] == "SYNWAVE-STUDIO":
        text += f"""
  server:
    name: Against the server with its simulated subsystem
    runs-on: ubuntu-24.04
    timeout-minutes: 15
    steps:
      - name: Check out repository
        uses: {CHECKOUT}
        with:
          persist-credentials: false
      - name: Check out SYNWAVE-SERVER
        uses: {CHECKOUT}
        with:
          repository: JuanenRac/SYNWAVE-SERVER
          ref: {STUDIO_SERVER_REF}
          path: synwave-server
          persist-credentials: false
      - name: Set up Node.js
        uses: {SETUP_NODE}
        with:
          node-version: "22"
      - name: Build the server
        working-directory: synwave-server
        run: |
          npm ci
          npm run build
      - name: Test against it
        env:
          SYNWAVE_SERVER_DIR: synwave-server
        run: |
          npm ci
          npm run test:server
"""
    if kind == "idf":
        text += f"""
  firmware:
    name: Compile the ESP32-P4 application
    runs-on: ubuntu-24.04
    timeout-minutes: 30
    container: espressif/idf:v5.5.5
    steps:
      - name: Check out repository
        uses: {CHECKOUT}
        with:
          persist-credentials: false
      - name: Build
        shell: bash
        run: |
          . "$IDF_PATH/export.sh"
          idf.py set-target esp32p4
          idf.py build
"""
    return text


def codeql_yaml(entry: dict) -> str:
    languages = ["python", "actions"]
    languages += {"node-server": ["javascript-typescript"], "node-web": ["javascript-typescript"], "sdk": ["javascript-typescript"],
                  "cpp": ["c-cpp"], "cpp-python": ["c-cpp"], "idf": ["c-cpp"], "rust": ["rust"]}.get(entry["ci"], [])
    listed = "".join(f'          - "{language}"\n' for language in languages)
    return HEADER.format(title="CodeQL", license=entry["license"]) + f"""
name: CodeQL

# Findings are warnings in the Security tab; this workflow does not gate merges.
on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: codeql-${{{{ github.ref }}}}
  cancel-in-progress: true

jobs:
  analyze:
    name: Analyze (${{{{ matrix.language }}}})
    runs-on: ubuntu-latest
    timeout-minutes: 30
    permissions:
      contents: read
      security-events: write
    strategy:
      fail-fast: false
      matrix:
        language:
{listed}    steps:
      - uses: {CHECKOUT}
        with:
          persist-credentials: false
      - uses: {CODEQL_INIT}
        with:
          languages: ${{{{ matrix.language }}}}
          build-mode: none
      - uses: {CODEQL_ANALYZE}
        with:
          category: "/language:${{{{ matrix.language }}}}"
"""


def zizmor_yaml(entry: dict) -> str:
    return HEADER.format(title="Static analysis of the workflows", license=entry["license"]) + f"""
name: zizmor

on:
  pull_request:
  push:
    branches:
      - main
    paths:
      - ".github/workflows/**"
  workflow_dispatch:

permissions: {{}}

concurrency:
  group: zizmor-${{{{ github.ref }}}}
  cancel-in-progress: ${{{{ github.ref != 'refs/heads/main' }}}}

jobs:
  zizmor:
    name: zizmor
    permissions:
      contents: read
    uses: {ZIZMOR}
    with:
      min-severity: high
"""


def dependabot(entry: dict) -> str:
    ecosystems = [("github-actions", "/")]
    ecosystems += {"node-server": [("npm", "/")], "node-web": [("npm", "/")], "sdk": [("npm", "/typescript")], "rust": [("cargo", "/")],
                   "android": [("gradle", "/")], "watch": [("gradle", "/")]}.get(entry["ci"], [])
    out = "version: 2\nupdates:\n"
    for name, directory in ecosystems:
        out += f"""  - package-ecosystem: "{name}"
    directory: "{directory}"
    schedule:
      interval: "weekly"
      day: "friday"
    open-pull-requests-limit: 3
    cooldown:
      default-days: 7
    labels:
      - "dependencies"
    groups:
      {name.replace('-', '_')}_updates:
        patterns:
          - "*"
"""
    return out


def form(title: str, name: str, description: str, label: str, fields: list[tuple[str, str]]) -> str:
    body = "".join(f"""  - type: textarea
    id: {field}
    attributes:
      label: {text}
    validations:
      required: true
""" for field, text in fields)
    return f"""name: {name}
description: {description}
title: "[{title}]: "
labels: ["{label}"]
body:
{body}"""


def community(entry: dict) -> dict[str, str]:
    name = entry["name"]
    return {
        "SECURITY.md": f"""# Security policy

Report a vulnerability in {name} privately to `electrohobby3d@gmail.com`. Please do not publish it in a public issue before a fix exists.

Never put in an issue, a log or a screenshot: passwords, tokens, signing keys, stored settings or the addresses of a private network.

SYNWAVE controls radio equipment, so these are vulnerabilities: any way to enable transmission without the required permission or past the interlock, to
act on the server without authenticating, and to install software that was not verified.

Only the latest release is supported.
""",
        "CONTRIBUTING.md": f"""# Contributing to {name}

1. **Before a pull request** run `python -I tools/synwave_ci_validate.py` and the tests of the project: both must pass.
2. **The README exists in eight languages.** They are generated from the sources in SYNWAVE-DOCS, so a change of text is made there.
3. **Texts that people read** exist in eight languages: English, Spanish, French, Italian, German, Chinese, Japanese and European Portuguese.
4. **A change to a message between components** starts in SYNWAVE-CORE.
5. **Do not describe as working on hardware** what has only been built or simulated.
6. Commits are written in English, small and about one thing. No secrets in the repository.
""",
        "SUPPORT.md": f"""# Support

Read the README and the files in the repository before opening an issue. Say which version of {name} you use, what you did, what you expected and what
happened, and add a log with passwords, tokens and private addresses removed. Contact: `electrohobby3d@gmail.com`.
""",
        ".github/PULL_REQUEST_TEMPLATE.md": """## Summary

Describe the observable change and the repository or contract affected.

## Validation

- [ ] Ran `build-test` or the equivalent test suite.
- [ ] Version, manifest and changelog remain synchronized.
- [ ] Updated the README sources when the documentation changed.

## Safety and compatibility

- [ ] This change does not bypass the hardware interlock or enable transmission by default.
- [ ] Contract impact is described below; `None` is explicit when there is none.
""",
        ".github/ISSUE_TEMPLATE/config.yml": """blank_issues_enabled: false
contact_links:
  - name: Ecosystem status dashboard
    url: https://juanenrac.github.io/JuanenRac/
    about: Check public project status, version, maturity and relationships.
  - name: Security policy
    url: https://github.com/JuanenRac/JuanenRac/blob/main/SECURITY.md
    about: Do not disclose security-sensitive information in a public issue.
""",
        ".github/ISSUE_TEMPLATE/bug-report.yml": form("Bug", "Software bug report", "Report a reproducible software, build or CI defect.", "bug",
                                                      [("reproduction", "Reproduction steps (no tokens or private logs)"), ("expected", "Expected and actual result")]),
        ".github/ISSUE_TEMPLATE/documentation.yml": form("Docs", "Documentation correction", "Report a missing, stale or unclear item of documentation.",
                                                         "documentation", [("issue", "What is incorrect or missing?")]),
        ".github/ISSUE_TEMPLATE/hardware-validation.yml": form("Hardware", "Hardware validation result", "Record a controlled test on real hardware.",
                                                               "status: needs hardware to verify",
                                                               [("configuration", "Safe test configuration (dummy load, limits, licence)"), ("result", "Observed result and evidence")]),
        ".github/ISSUE_TEMPLATE/improvement.yml": form("Improvement", "Improvement proposal", "Propose a bounded improvement.", "enhancement",
                                                       [("problem", "Problem to solve"), ("proposal", "Proposed change and acceptance criteria")]),
        ".gitignore": """__pycache__/
*.py[cod]
*.egg-info/
.venv/
.coverage
node_modules/
dist/
build/
target/
.gradle/
.kotlin/
local.properties
*.jks
*.keystore
*.vvp
sdkconfig
sdkconfig.old
managed_components/
.env
""",
        ".gitattributes": """# Text is kept with LF; Windows batch files keep CRLF on every platform.
* text=auto eol=lf
*.bat text eol=crlf
*.jar binary
""",
    }


# ---- the updater: pytest, a virtual environment of its own and no hardware -------------------------------------------------------------------------
UPDATER = "SYNWAVE-UPDATER"


def updater_files(checkout: str, setup_python: str) -> dict[str, str]:
    """The workflow and the launchers of the updater, which replace the ones of the other repositories."""
    head = "# SYNWAVE - written by the generators of SYNWAVE-DOCS; do not edit this copy.\n"
    files = {".github/workflows/ci.yml": head + f"""name: SYNWAVE updater CI

on:
  push:
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: ${{{{ github.workflow }}}}-${{{{ github.ref }}}}
  cancel-in-progress: ${{{{ github.ref != 'refs/heads/main' }}}}

jobs:
  baseline:
    name: Validate, lint and test
    runs-on: ubuntu-24.04
    timeout-minutes: 30
    steps:
      - name: Check out repository
        uses: {checkout}
        with:
          persist-credentials: false
      - name: Set up Python
        uses: {setup_python}
        with:
          python-version: "3.11"
      - name: Validate manifest and documents
        run: python tools/synwave_ci_validate.py
      - name: Install the development tools
        run: python -m pip install -e ".[dev]"
      - name: Lint and type-check
        run: |
          python -m ruff check src tests
          python -m mypy
      - name: Test
        run: python -m pytest tests -q
"""}
    steps = {"build": [("pip", 'install -e ".[dev,gui]"')], "test": [("pytest", "tests -q")],
             "build-test": [("pip", 'install -e ".[dev,gui]"'), ("ruff", "check src tests"), ("mypy", ""), ("pytest", "tests -q")]}
    for script, lines in steps.items():
        sh = ["#!/usr/bin/env bash", "# SYNWAVE-UPDATER. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.", "set -euo pipefail",
              'cd "$(dirname "${BASH_SOURCE[0]}")"', "[ -d .venv ] || python3 -m venv .venv", "source .venv/bin/activate"]
        bat = ["@echo off", "REM SYNWAVE-UPDATER. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.", 'cd /d "%~dp0"',
               "if not exist .venv\\Scripts\\python.exe py -3 -m venv .venv", "if errorlevel 1 exit /b 1"]
        for module, arguments in lines:
            sh.append(f"python -m {module} {arguments}".rstrip())
            bat += [f".venv\\Scripts\\python.exe -m {module} {arguments}".rstrip(), "if errorlevel 1 exit /b 1"]
        files[f"{script}.sh"] = "\n".join(sh) + "\n"
        files[f"{script}.bat"] = "\n".join(bat) + "\n"
    files["run.sh"] = ("#!/usr/bin/env bash\n# SYNWAVE-UPDATER. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.\n"
                       'cd "$(dirname "${BASH_SOURCE[0]}")"\nPY=python3\n[ -x .venv/bin/python ] && PY=.venv/bin/python\n'
                       'PYTHONPATH="$PWD/src" exec "$PY" -m synwave_updater.main "$@"\n')
    files["run.bat"] = ("@echo off\nREM SYNWAVE-UPDATER. Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.\n"
                        'cd /d "%~dp0"\nif "%~1"=="" (\n  wscript.exe //B "%~dp0run-gui.vbs"\n  exit /b\n)\nset "PYTHONPATH=%~dp0src"\nif exist .venv\\Scripts\\python.exe (\n  .venv\\Scripts\\python.exe -m synwave_updater.main %*\n'
                        ") else (\n  py -3 -m synwave_updater.main %*\n)\n")
    return files


def shared(entry: dict) -> dict[str, str]:
    name = entry["name"]
    build, test = commands(entry)
    validate = "python tools/synwave_ci_validate.py"
    out = community(entry)
    out["tools/synwave_ci_validate.py"] = (TOOLS / "synwave_ci_validate.py").read_text(encoding="utf-8")
    license_file = TOOLS / "licenses" / ("CERN-OHL-S-2.0.txt" if entry["license"] == CERN else "GPL-3.0.txt")
    out["LICENSE"] = license_file.read_text(encoding="utf-8")
    out["CODE_OF_CONDUCT.md"] = (TOOLS / "licenses" / "CODE_OF_CONDUCT.md").read_text(encoding="utf-8")
    out[".github/dependabot.yml"] = dependabot(entry)
    out[".github/workflows/ci.yml"] = ci_yaml(entry)
    out[".github/workflows/codeql.yml"] = codeql_yaml(entry)
    out[".github/workflows/zizmor.yml"] = zizmor_yaml(entry)
    for script, lines in (("build", build), ("test", test), ("build-test", [validate, *build, *test])):
        out[f"{script}.sh"] = sh(entry, lines)
        out[f"{script}.bat"] = bat(entry, lines)
    if name in RUN:
        out["run.sh"] = sh(entry, [RUN[name]])
        out["run.bat"] = bat(entry, [RUN[name]])
    if name == UPDATER:
        out.update(updater_files(CHECKOUT, SETUP_PYTHON))
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    stale = []
    for name, entry in BY_NAME.items():
        for relative, text in shared(entry).items():
            path = ROOT / name / relative
            data = text.replace("\r\n", "\n")
            if relative.endswith(".bat"):
                data = data.replace("\n", "\r\n")
            if path.is_file() and path.read_bytes() == data.encode("utf-8"):
                continue
            stale.append(f"{name}/{relative}")
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data.encode("utf-8"))
    if check and stale:
        print(f"SYNC=FAIL {len(stale)} files differ: " + ", ".join(stale[:8]))
        return 1
    print(f"SYNC=PASS repositories={len(REPOSITORIES)} written={0 if check else len(stale)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
