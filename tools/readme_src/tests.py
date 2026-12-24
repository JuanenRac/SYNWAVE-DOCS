# =============================================================================
# SYNWAVE - tools/readme_src/tests.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Automated tests that the CI of main runs in each repository (passed, not skipped) and the runner. A repository without a countable run has no row."""

LABEL = {'en': 'Tests', 'es': 'Pruebas', 'de': 'Tests', 'fr': 'Tests', 'it': 'Test', 'ja': 'テスト', 'zh': '测试', 'pt': 'Testes'}

TESTS = {
    "SYNWAVE-ANDROID": (121, "`gradle test`"),
    "SYNWAVE-BROADCAST": (41, "`cargo test`"),
    "SYNWAVE-CONTROL": (26, "`ctest`"),
    "SYNWAVE-CORE": (250, "`unittest`"),
    "SYNWAVE-DOCS": (7, "`unittest`"),
    "SYNWAVE-ENCODER": (37, "`ctest`"),
    "SYNWAVE-FPGA": (27, "`iverilog`, `unittest`"),
    "SYNWAVE-FIRMWARE": (17, "`ctest`"),
    "SYNWAVE-HARDWARE": (17, "`unittest`"),
    "SYNWAVE-HMI": (31, "`ctest`"),
    "SYNWAVE-INFRA": (58, "`unittest`"),
    "SYNWAVE-IOS": (64, "`swift test`"),
    "SYNWAVE-MEDIA": (14, "`ctest`"),
    "SYNWAVE-MUX": (36, "`ctest`"),
    "SYNWAVE-OS": (98, "`unittest`"),
    "SYNWAVE-PA": (66, "`unittest`"),
    "SYNWAVE-POWER": (74, "`unittest`"),
    "SYNWAVE-RF": (8, "`ctest`"),
    "SYNWAVE-RF-ANALYZER": (182, "`ctest`, `unittest`"),
    "SYNWAVE-SDK": (224, "`unittest`, `node --test`"),
    "SYNWAVE-SERVER": (442, "`node --test`"),
    "SYNWAVE-STUDIO": (464, "`vitest`"),
    "SYNWAVE-TEST": (327, "`unittest`"),
    "SYNWAVE-TOOLS": (138, "`unittest`"),
    "SYNWAVE-UPDATER": (1117, "`pytest`"),
    "SYNWAVE-WATCH-ANDROID": (32, "`gradle test`"),
}
