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
# repositories on hold: their CI files stay as they are until work starts on them again (no push filter, their own CodeQL pin)
ON_HOLD = {"SYNWAVE-IOS": "536ab0cf61cdc964bbc218ac93b5274e7c297b2c"}
ZIZMOR = "JuanenRac/JuanenRac/.github/workflows/zizmor.yml@4552158e2195748d66a5cc81d0ff6f12ad039935 # main"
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
    "fpga": (["iverilog -g2012 -Wall -o tx_guard_tb.vvp rtl/synwave_tx_guard.sv tb/synwave_tx_guard_tb.sv",
              "iverilog -g2012 -Wall -o status_regs_tb.vvp rtl/synwave_ref_meter.sv rtl/synwave_status_regs.sv tb/synwave_status_regs_tb.sv",
              "iverilog -g2012 -Wall -o mute_check_tb.vvp rtl/synwave_mute_check.sv tb/synwave_mute_check_tb.sv",
              "iverilog -g2012 -Wall -o swctrl_regs_tb.vvp rtl/synwave_swctrl_regs.sv tb/synwave_swctrl_regs_tb.sv",
              "iverilog -g2012 -Wall -o holdover_guard_tb.vvp rtl/synwave_holdover_guard.sv tb/synwave_holdover_guard_tb.sv"],
             ["vvp -N tx_guard_tb.vvp",
              "vvp -N status_regs_tb.vvp",
              "vvp -N mute_check_tb.vvp",
              "vvp -N swctrl_regs_tb.vvp",
              "vvp -N holdover_guard_tb.vvp"]),
    "android": (["./gradlew :app:assembleDebug"], ["./gradlew :app:testDebugUnitTest"]),
    "watch": (["./gradlew -PsynwaveWear :wear:assembleDebug"], ["./gradlew test"]),
    "ios": (["swift build"], ["swift test"]),
}
RUN = {"SYNWAVE-SERVER": "npm start", "SYNWAVE-STUDIO": "npm run dev", "SYNWAVE-TOOLS": "python -m synwave_tools ..", "SYNWAVE-TEST": "python -m synwave_sim"}
# repositories whose tests need packages that do not come with Python (the same as in their pyproject.toml)
PIP = {"SYNWAVE-RF-ANALYZER": ["numpy>=1.26"]}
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
    if entry["name"] in PIP:
        wanted = " ".join(f'"{package}"' for package in PIP[entry["name"]])
        steps.append(f"""      - name: Install the Python packages
        run: python -m pip install {wanted}
""")
    env = f"        env:\n          PYTHONPATH: {python_path(entry)}\n" if python_path(entry) else ""
    if entry["name"] == "SYNWAVE-MEDIA":
        # libsrt for the SRT input; ffmpeg and an Icecast server as the other side of the interoperability tests
        steps.append("""      - name: Install libsrt, ffmpeg and Icecast
        run: |
          sudo apt-get update
          sudo DEBIAN_FRONTEND=noninteractive apt-get install --yes libsrt-openssl-dev ffmpeg icecast2
""")
    for title, lines in (("Build", build), ("Test", test)):
        if entry["name"] == "SYNWAVE-MEDIA" and title == "Test":
            env = "        env:\n          SYNWAVE_INTEROP_REQUIRED: \"1\"\n"
        steps.append(f"      - name: {title}\n        run: |\n" + "".join(f"          {line}\n" for line in lines) + env)
    text = HEADER.format(title="CI baseline", license=entry["license"]) + f"""
name: SYNWAVE CI

on:
  push:
    branches: [main]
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
    runs-on: {"macos-latest" if kind == "ios" else "ubuntu-24.04"}
    timeout-minutes: 30
    steps:
""" + "\n".join(steps)
    if kind == "ios":
        text += ios_app_job(entry["name"])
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


# ---- the iPhone app: its Xcode project is made on the runner; nothing is signed -------------------------------------------------------------------
def ios_project(name: str) -> str:
    return """      - name: Make the Xcode project
        run: |
          brew install xcodegen
          xcodegen generate
"""


def ios_app_job(name: str) -> str:
    return f"""
  app:
    name: Build the app for the iPhone simulator
    runs-on: macos-latest
    timeout-minutes: 30
    steps:
      - name: Check out repository
        uses: {CHECKOUT}
        with:
          persist-credentials: false
""" + ios_project(name) + f"""      - name: Build
        run: |
          xcodebuild -project {name}.xcodeproj -scheme SYNWAVE -destination 'generic/platform=iOS Simulator' CODE_SIGNING_ALLOWED=NO build
"""


def ios_unsigned_yaml(entry: dict) -> str:
    name = entry["name"]
    text = HEADER.format(title="the iPhone app without a signature: a build for the simulator and an unsigned IPA", license=entry["license"]) + """#
# Run by hand only (Run workflow). Nothing here is signed, published or released and no secret is used. The IPA carries no signature, so it does
# not install as it is: a person signs it with their own Apple ID (AltStore or Sideloadly).

name: iOS unsigned build

on:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: unsigned-build-${{ github.ref }}
  cancel-in-progress: false

jobs:
"""
    for job, title, destination, folder, pack in (
        ("simulator", "Simulator build (.app, unsigned)", "generic/platform=iOS Simulator", "Release-iphonesimulator",
         f'''          file="{name}-$VERSION-simulator-unsigned.app.zip"
          ditto -c -k --sequesterRsrc --keepParent "$app" "$RUNNER_TEMP/out/$file"
'''),
        ("ipa", "Unsigned IPA for a real iPhone", "generic/platform=iOS", "Release-iphoneos",
         f'''          file="{name}-$VERSION-unsigned.ipa"
          mkdir -p "$RUNNER_TEMP/pack/Payload"
          cp -R "$app" "$RUNNER_TEMP/pack/Payload/"
          ( cd "$RUNNER_TEMP/pack" && zip -qry "$RUNNER_TEMP/out/$file" Payload )
'''),
    ):
        text += f"""  {job}:
    name: {title}
    runs-on: macos-latest
    timeout-minutes: 45
    steps:
      - name: Check out repository
        uses: {CHECKOUT}
        with:
          persist-credentials: false
""" + ios_project(name) + f"""      - name: Build without signing
        run: |
          xcodebuild -project {name}.xcodeproj -scheme SYNWAVE -configuration Release -destination '{destination}' \\
            -derivedDataPath "$RUNNER_TEMP/derived" CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY="" build
      - name: Pack and write the checksum
        run: |
          set -euo pipefail
          VERSION="$(python3 -c "import json; print(json.load(open('synwave.project.json', encoding='utf-8'))['version'])")"
          app="$(find "$RUNNER_TEMP/derived/Build/Products/{folder}" -maxdepth 1 -name '*.app' -type d | head -n 1)"
          test -d "$app"
          mkdir -p "$RUNNER_TEMP/out"
{pack}          ( cd "$RUNNER_TEMP/out" && shasum -a 256 "$file" | tee "SHA256SUMS-{job}.txt" )
          cat "$RUNNER_TEMP/out/SHA256SUMS-{job}.txt" >> "$GITHUB_STEP_SUMMARY"
      - name: Keep the build
        uses: {UPLOAD}
        with:
          name: {name}-{job}-unsigned
          path: ${{{{ runner.temp }}}}/out
          retention-days: 14
          if-no-files-found: error
"""
        if job == "simulator":
            text += "\n"
    return text


def codeql_yaml(entry: dict) -> str:
    languages = ["python", "actions"]
    languages += {"node-server": ["javascript-typescript"], "node-web": ["javascript-typescript"], "sdk": ["javascript-typescript"],
                  "cpp": ["c-cpp"], "cpp-python": ["c-cpp"], "idf": ["c-cpp"], "rust": ["rust"]}.get(entry["ci"], [])
    pin = ON_HOLD.get(entry["name"])
    init = f"github/codeql-action/init@{pin} # v4" if pin else CODEQL_INIT
    analyze = f"github/codeql-action/analyze@{pin} # v4" if pin else CODEQL_ANALYZE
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
      - uses: {init}
        with:
          languages: ${{{{ matrix.language }}}}
          build-mode: none
      - uses: {analyze}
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
    branches: [main]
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


# ---- package builds: repositories whose sources give a file that can be installed ----------------------------------------------------------------
DOWNLOAD = "actions/download-artifact@9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8.0.2"
UPLOAD = "actions/upload-artifact@cf430e030ddbb5b0abf93d22962f4752f3646cd9 # v7.0.2"
ATTEST = "actions/attest-build-provenance@4d101475d8b20a2381f78447822ac1eab6504dd8 # v4.2.2"
PACKAGES = {"SYNWAVE-CORE": "wheel", "SYNWAVE-TEST": "wheel", "SYNWAVE-RF-ANALYZER": "wheel", "SYNWAVE-UPDATER": "wheel", "SYNWAVE-SDK": "sdk",
            "SYNWAVE-SERVER": "server", "SYNWAVE-STUDIO": "web", "SYNWAVE-HMI": "idf",
            # parts of the compute module that the update agent installs (docs/API.md of SYNWAVE-SERVER names what each package holds)
            "SYNWAVE-MUX": "mux", "SYNWAVE-ENCODER": "encoder", "SYNWAVE-TOOLS": "tools", "SYNWAVE-OS": "os",
            # installed by update_cm5.py of SYNWAVE-OS (tools/radio_cm5.py)
            "SYNWAVE-BROADCAST": "broadcast", "SYNWAVE-CONTROL": "control"}
# built for the processor of the compute module
ARM = ("broadcast", "control")
# built for arm64 (the compute module) and amd64, one package each, by tools/make_package.py of the repository
# part: (folder of CMake, targets)
BOTH = {"mux": (".", "synwave-muxd synwave-leveller"), "encoder": (".", "synwave-encoderd synwave-aacenc"),
        "tools": ("src/native", "synwave-rx")}

PACK_TAR = """          python3 - "out/__NAME__-$VERSION.tgz" <<'PY'
          import gzip, os, sys, tarfile
          from pathlib import Path

          entries = []
          for source in __PARTS__:
              path = Path(source)
              if path.is_dir():
                  entries += [item for item in sorted(path.rglob("*")) if item.is_file() and not item.name.endswith(".map")]
              elif path.is_file():
                  entries.append(path)
              else:
                  raise SystemExit("::error::missing " + source)
          with open(sys.argv[1], "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, compresslevel=9, mtime=0) as zipped:
              with tarfile.open(fileobj=zipped, mode="w", format=tarfile.GNU_FORMAT) as tar:
                  for path in entries:
                      info = tarfile.TarInfo(path.as_posix())
                      info.size = path.stat().st_size
                      info.mode = 0o644
                      info.mtime = int(os.environ["SOURCE_DATE_EPOCH"])
                      with open(path, "rb") as handle:
                          tar.addfile(info, handle)
          print(len(entries), "files packed")
          PY
"""


def run_step(title: str, script: str) -> str:
    return f"      - name: {title}\n        shell: bash\n        run: |\n          set -euo pipefail\n" + script


def lines_of(*lines: str) -> str:
    return "".join(f"          {line}\n" for line in lines)


def pack_tar(name: str, parts: list[str]) -> str:
    return PACK_TAR.replace("__NAME__", name).replace("__PARTS__", repr(parts))


def setup_python() -> str:
    return f"""      - name: Set up Python
        uses: {SETUP_PYTHON}
        with:
          python-version: "3.11"
"""


def setup_node() -> str:
    return f"""      - name: Set up Node.js
        uses: {SETUP_NODE}
        with:
          node-version: "22"
"""


# A package of a part: the files flat at the top, each with its name, and a VERSION file that states the same version as the name.
PACK_PART = """          python3 - "out/synwave-__PART__-$VERSION.tgz" <<'PY'
          import gzip, io, os, sys, tarfile
          from pathlib import Path

          entries = [("VERSION", (os.environ["VERSION"] + "\\n").encode())]
          for source, name in __FILES__:
              path = Path(source)
              if path.is_dir():
                  entries += [((Path(name) / item.relative_to(path)).as_posix(), item.read_bytes())
                              for item in sorted(path.rglob("*")) if item.is_file() and "__pycache__" not in item.parts]
              elif path.is_file():
                  entries.append((name, path.read_bytes()))
              else:
                  raise SystemExit("::error::missing " + source)
          with open(sys.argv[1], "wb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, compresslevel=9, mtime=0) as zipped:
              with tarfile.open(fileobj=zipped, mode="w", format=tarfile.GNU_FORMAT) as tar:
                  for name, data in entries:
                      info = tarfile.TarInfo(name)
                      info.size = len(data)
                      info.mode = 0o644
                      info.mtime = int(os.environ["SOURCE_DATE_EPOCH"])
                      tar.addfile(info, io.BytesIO(data))
          print(len(entries), "files packed")
          PY
"""


def pack_part(part: str, files: list[tuple[str, str]]) -> str:
    return PACK_PART.replace("__PART__", part).replace("__FILES__", repr(files))


def build_programs(*targets: str) -> str:
    return run_step("Build the programs", lines_of(
        "cmake -S . -B build -DCMAKE_BUILD_TYPE=Release", f"cmake --build build --target {' '.join(targets)} -j 4",
        'test "$(uname -m)" = aarch64'))


def part_steps(kind: str) -> str:
    pack = lines_of("mkdir -p out")
    if kind in BOTH:
        folder, targets = BOTH[kind]
        pack = run_step("Pack the programs", lines_of('python3 tools/make_package.py --build build --out out --arch "$ARCH"'))
        pack = pack.replace("        shell: bash\n", "        shell: bash\n        env:\n          ARCH: ${{ matrix.arch }}\n")
        return run_step("Build the programs", lines_of(
            f"cmake -S {folder} -B build -DCMAKE_BUILD_TYPE=Release", f"cmake --build build --target {targets} -j 4")) + pack
    if kind == "broadcast":
        names = ("synwave-fm", "synwave-broadcastd")
        build = run_step("Build the programs", lines_of("cargo build --release --locked", 'test "$(uname -m)" = aarch64'))
        return build + run_step("Pack the programs", pack + pack_part("broadcast", [(f"target/release/{n}", n) for n in names]))
    if kind == "control":
        files = [("build/synwave-supervisor-sim", "synwave-supervisor-sim"),
                 ("tests/transmitter_limits_example.cfg", "limits.example.cfg")]
        return build_programs("synwave-supervisor-sim") + run_step("Pack the programs", pack + pack_part("control", files))
    return run_step("Pack the files", pack + pack_part("os", [("systemd", "systemd"), ("tools", "tools"), ("config", "config")]))


def package_steps(entry: dict) -> str:
    kind = PACKAGES[entry["name"]]
    slug = entry["name"].lower()
    wheel = run_step("Build the wheel and the source archive", lines_of(
        "python -m pip install build==1.3.0", "python -m build --outdir out", "ls -l out"))
    check_wheel = run_step("Install the wheel in a clean environment and import it", lines_of(
        'python -m venv "$RUNNER_TEMP/clean"', '"$RUNNER_TEMP/clean/bin/python" -m pip install --no-deps out/*.whl',
        'cd "$RUNNER_TEMP"', '"$RUNNER_TEMP/clean/bin/python" -c "import importlib.metadata as m, importlib, os; d = m.distribution(os.environ[\'DIST\']); '
        'names = sorted({f.parts[0] for f in d.files if f.name == \'__init__.py\'}); assert names, d.files; [importlib.import_module(n) for n in names]; '
        'assert d.version == os.environ[\'VERSION\'], d.version; print(names, d.version)"'))
    dist = {"SYNWAVE-CORE": "synwave-core", "SYNWAVE-TEST": "synwave-sim", "SYNWAVE-RF-ANALYZER": "synwave-analyzer", "SYNWAVE-UPDATER": "synwave-updater",
            "SYNWAVE-SDK": "synwave-sdk"}.get(entry["name"])
    check_wheel = check_wheel.replace("        shell: bash\n", f"        shell: bash\n        env:\n          DIST: {dist}\n")
    if kind == "wheel":
        return setup_python() + wheel + check_wheel
    if kind == "sdk":
        return setup_python() + setup_node() + wheel + check_wheel + run_step("Check and pack the TypeScript client", lines_of(
            "npm --prefix typescript ci --ignore-scripts", "npm --prefix typescript run typecheck", '(cd typescript && npm pack --pack-destination ../out)', "ls -l out"))
    if kind in ("mux", "encoder", "tools", "os", "broadcast", "control"):
        return part_steps(kind)
    if kind == "server":
        return setup_node() + run_step("Install the locked dependencies and build", lines_of(
            "npm ci --ignore-scripts", "npm run typecheck", "npm run build", "node --check dist/server.mjs")) + run_step(
            "Pack the program", lines_of("mkdir -p out") + pack_tar(slug, ["dist", "package.json", "package-lock.json", ".env.example", "LICENSE", "README.md"])) + run_step(
            "Pack the update agent", pack_part("agent", [("dist/update-agent.mjs", "update-agent.mjs")]))
    if kind == "web":
        return setup_node() + run_step("Install the locked dependencies and build", lines_of(
            "npm ci --ignore-scripts", "npm run typecheck", "npm run build", "test -f dist/index.html")) + run_step(
            "Pack the site", lines_of("mkdir -p out") + pack_tar(slug, ["dist", "LICENSE", "README.md"]))
    return run_step("Build the ESP32-P4 application and name the images", lines_of(
        '. "$IDF_PATH/export.sh"', "idf.py set-target esp32p4", "idf.py build", "idf.py merge-bin -o merged.bin", "mkdir -p out",
        f'cp build/{slug.replace("-", "_")}.bin "out/{slug}-$VERSION-esp32p4-app.bin"', f'cp build/merged.bin "out/{slug}-$VERSION-esp32p4-complete.bin"',
        f'grep -aqF "$VERSION" "out/{slug}-$VERSION-esp32p4-app.bin" || {{ echo "::error::the image does not carry the version $VERSION"; exit 1; }}', "ls -l out"))


def package_yaml(entry: dict) -> str:
    name = entry["name"]
    idf = PACKAGES[name] == "idf"
    container = "    container: espressif/idf:v5.5.5\n" if idf else ""
    signature = "unsigned"
    text = HEADER.format(title="Manual package build (build here, sign locally)", license=entry["license"]) + f"""#
# Started by hand only (workflow_dispatch). It builds the commit of the main branch it was started from, writes SHA256SUMS, attests the provenance of
# the files and uploads them as one artifact. It holds no key, signs nothing ({signature} files) and publishes no release.

name: Package build (manual)

on:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: package-build-${{{{ github.ref }}}}
  cancel-in-progress: false

jobs:
  build:
    name: Build and attest
    runs-on: {"ubuntu-24.04-arm" if PACKAGES[name] in ARM else "ubuntu-24.04"}
{container}    timeout-minutes: 30
    permissions:
      contents: read
      id-token: write
      attestations: write
    outputs:
      version: ${{{{ steps.plan.outputs.version }}}}
    steps:
      - name: Check out repository
        uses: {CHECKOUT}
        with:
          persist-credentials: false
          fetch-depth: 0

      - name: Check the commit and the version
        id: plan
        shell: bash
        run: |
          set -euo pipefail
          git config --global --add safe.directory "$GITHUB_WORKSPACE"
          # only code that is already in main is built
          git merge-base --is-ancestor HEAD refs/remotes/origin/main || {{ echo "::error::this commit is not part of the main branch"; exit 1; }}
          version="$(python3 -c "import json; print(json.load(open('synwave.project.json', encoding='utf-8'))['version'])")"
          [[ "$version" =~ ^[0-9]+\\.[0-9]+\\.[0-9]+(\\.[0-9]+)?$ ]] || {{ echo "::error::unexpected version $version"; exit 1; }}
          grep -q "^## \\[$version\\]" CHANGELOG.md || {{ echo "::error::CHANGELOG.md has no section for $version"; exit 1; }}
          echo "version=$version" >> "$GITHUB_OUTPUT"
          echo "VERSION=$version" >> "$GITHUB_ENV"
          echo "SOURCE_DATE_EPOCH=$(git log -1 --format=%ct HEAD)" >> "$GITHUB_ENV"

""" + package_steps(entry) + f"""
      - name: Write SHA256SUMS
        shell: bash
        run: |
          set -euo pipefail
          cd out
          sha256sum -- * > ../SHA256SUMS
          mv ../SHA256SUMS .
          cat SHA256SUMS
          {{ echo "### {name} $VERSION (unsigned)"; sed 's/^/- /' SHA256SUMS; }} >> "$GITHUB_STEP_SUMMARY"

      - name: Attest the provenance of the files
        uses: {ATTEST}
        with:
          subject-path: out/*

      - name: Upload the build
        uses: {UPLOAD}
        with:
          name: {name.lower()}-${{{{ steps.plan.outputs.version }}}}
          path: out/*
          if-no-files-found: error
          retention-days: 30

  verify:
    name: Verify the artifact
    needs: build
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    permissions:
      contents: read
      attestations: read
    steps:
      - name: Download the build
        uses: {DOWNLOAD}
        with:
          name: {name.lower()}-${{{{ needs.build.outputs.version }}}}
          path: build

      - name: Check hashes and attestation
        shell: bash
        env:
          GH_TOKEN: ${{{{ github.token }}}}
        run: |
          set -euo pipefail
          cd build
          sha256sum -c SHA256SUMS
          for file in *; do
            gh attestation verify "$file" --repo "$GITHUB_REPOSITORY" --signer-workflow "$GITHUB_REPOSITORY/.github/workflows/package-build.yml" --source-digest "$GITHUB_SHA" >/dev/null
            echo "attestation ok: $file"
          done
"""
    return two_processors(name, text) if PACKAGES[name] in BOTH else text


def two_processors(name: str, text: str) -> str:
    """One build job per processor; their files are put together, listed, attested and uploaded by one job more."""
    start = text.index("      - name: Write SHA256SUMS\n")
    middle = text.index("      - name: Attest the provenance of the files\n")
    end = text.index("  verify:\n")
    build, sums, rest = text[:start], text[start:middle], text[middle:end]
    build = build.replace("""  build:
    name: Build and attest
    runs-on: ubuntu-24.04
""", """  build:
    name: Build (${{ matrix.arch }})
    strategy:
      fail-fast: true
      matrix:
        include:
          - arch: arm64
            runner: ubuntu-24.04-arm
          - arch: amd64
            runner: ubuntu-24.04
    runs-on: ${{ matrix.runner }}
""").replace("""    permissions:
      contents: read
      id-token: write
      attestations: write
    outputs:
""", """    outputs:
""")
    build += f"""      - name: Keep the files of this processor
        uses: {UPLOAD}
        with:
          name: parts-${{{{ matrix.arch }}}}
          path: out/*
          if-no-files-found: error
          retention-days: 1

"""
    assemble = f"""  assemble:
    name: List and attest
    needs: build
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    permissions:
      contents: read
      id-token: write
      attestations: write
    steps:
      - name: Download the files of both processors
        uses: {DOWNLOAD}
        with:
          pattern: parts-*
          merge-multiple: true
          path: out

""" + sums.replace("        shell: bash\n", "        shell: bash\n        env:\n          VERSION: ${{ needs.build.outputs.version }}\n") + rest.replace(
        "${{ steps.plan.outputs.version }}", "${{ needs.build.outputs.version }}")
    verify = text[end:].replace("    needs: build\n", "    needs: [build, assemble]\n")
    return build + assemble + verify


# lines of .gitignore that only one repository needs
IGNORED_HERE = {"SYNWAVE-STUDIO": "test-results/\nshots/\n", "SYNWAVE-HMI": "dependencies.lock\n"}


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
    if name in ON_HOLD:
        out[".github/workflows/ci.yml"] = out[".github/workflows/ci.yml"].replace("  push:\n    branches: [main]\n", "  push:\n", 1)
    out[".github/workflows/codeql.yml"] = codeql_yaml(entry)
    out[".github/workflows/zizmor.yml"] = zizmor_yaml(entry)
    if entry["ci"] == "ios":
        out[".github/workflows/unsigned-build.yml"] = ios_unsigned_yaml(entry)
        out[".gitignore"] += ".build/\n.swiftpm/\n*.xcodeproj/\nxcuserdata/\nDerivedData/\nGenerated/\n"
    out[".gitignore"] += IGNORED_HERE.get(name, "")
    if name in PACKAGES:
        out[".github/workflows/package-build.yml"] = package_yaml(entry)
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
