# =============================================================================
# SYNWAVE - tools/readme_src/tests.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Automated tests that the CI of main runs in each repository (passed, not skipped) and the runner. A repository without a countable run has no row."""

LABEL = {'en': 'Tests', 'es': 'Pruebas', 'de': 'Tests', 'fr': 'Tests', 'it': 'Test', 'ja': 'テスト', 'zh': '测试', 'pt': 'Testes'}

TESTS = {
    "SYNWAVE-ANDROID": (96, "`gradle test`"),
    "SYNWAVE-BROADCAST": (41, "`cargo test`"),
    "SYNWAVE-CONTROL": (25, "`ctest`"),
    "SYNWAVE-CORE": (250, "`unittest`"),
    "SYNWAVE-DOCS": (7, "`unittest`"),
    "SYNWAVE-ENCODER": (34, "`ctest`"),
    "SYNWAVE-FPGA": (25, "`iverilog`, `unittest`"),
    "SYNWAVE-FIRMWARE": (17, "`ctest`"),
    "SYNWAVE-HARDWARE": (17, "`unittest`"),
    "SYNWAVE-HMI": (30, "`ctest`"),
    "SYNWAVE-INFRA": (58, "`unittest`"),
    "SYNWAVE-IOS": (64, "`swift test`"),
    "SYNWAVE-MEDIA": (10, "`ctest`"),
    "SYNWAVE-MUX": (36, "`ctest`"),
    "SYNWAVE-OS": (91, "`unittest`"),
    "SYNWAVE-PA": (66, "`unittest`"),
    "SYNWAVE-POWER": (74, "`unittest`"),
    "SYNWAVE-RF": (5, "`ctest`"),
    "SYNWAVE-RF-ANALYZER": (150, "`ctest`, `unittest`"),
    "SYNWAVE-SDK": (224, "`unittest`, `node --test`"),
    "SYNWAVE-SERVER": (409, "`node --test`"),
    "SYNWAVE-STUDIO": (437, "`vitest`"),
    "SYNWAVE-TEST": (326, "`unittest`"),
    "SYNWAVE-TOOLS": (112, "`unittest`"),
    "SYNWAVE-UPDATER": (1117, "`pytest`"),
    "SYNWAVE-WATCH-ANDROID": (32, "`gradle test`"),
}
