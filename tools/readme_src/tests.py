# =============================================================================
# SYNWAVE - tools/readme_src/tests.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Automated tests that the CI of main runs in each repository (passed, not skipped) and the runner. A repository without a countable run has no row."""

LABEL = {'en': 'Tests', 'es': 'Pruebas', 'de': 'Tests', 'fr': 'Tests', 'it': 'Test', 'ja': 'テスト', 'zh': '测试', 'pt': 'Testes'}

TESTS = {
    "SYNWAVE-BROADCAST": (38, "`cargo test`"),
    "SYNWAVE-CONTROL": (20, "`ctest`"),
    "SYNWAVE-CORE": (236, "`unittest`"),
    "SYNWAVE-DOCS": (7, "`unittest`"),
    "SYNWAVE-ENCODER": (30, "`ctest`"),
    "SYNWAVE-FIRMWARE": (17, "`ctest`"),
    "SYNWAVE-HARDWARE": (17, "`unittest`"),
    "SYNWAVE-HMI": (29, "`ctest`"),
    "SYNWAVE-INFRA": (58, "`unittest`"),
    "SYNWAVE-IOS": (53, "`swift test`"),
    "SYNWAVE-MEDIA": (7, "`ctest`"),
    "SYNWAVE-MUX": (30, "`ctest`"),
    "SYNWAVE-OS": (62, "`unittest`"),
    "SYNWAVE-PA": (66, "`unittest`"),
    "SYNWAVE-POWER": (65, "`unittest`"),
    "SYNWAVE-RF": (5, "`ctest`"),
    "SYNWAVE-RF-ANALYZER": (120, "`ctest`, `unittest`"),
    "SYNWAVE-SDK": (200, "`unittest`, `node --test`"),
    "SYNWAVE-SERVER": (338, "`node --test`"),
    "SYNWAVE-STUDIO": (374, "`vitest`"),
    "SYNWAVE-TEST": (280, "`unittest`"),
    "SYNWAVE-TOOLS": (54, "`unittest`"),
    "SYNWAVE-UPDATER": (1117, "`pytest`"),
}
