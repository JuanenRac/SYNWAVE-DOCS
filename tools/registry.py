#!/usr/bin/env python3
# =============================================================================
# SYNWAVE - tools/registry.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""The list of the repositories of SYNWAVE and the facts every generator needs.

One entry per repository. `ci` picks the workflow of sync_ci_tools.py, `license` picks the LICENSE file and `flow` is the chain drawn in
images/architecture.svg (title, subtitle). Change a fact here, then run sync_ci_tools.py, make_brand.py and make_readmes.py.
"""
from __future__ import annotations

ECOSYSTEM = "SYNWAVE"
OWNER = "JuanenRac"
VERSION = "0.0.2"
GPL = "GPL-3.0-or-later"
CERN = "CERN-OHL-S-2.0"

GROUPS = {
    "platform": "PLATFORM",
    "chain": "SIGNAL AND CONTROL CHAIN",
    "hardware": "HARDWARE AND FIRMWARE",
    "support": "SUPPORT",
}


def _r(name, group, kind, ci, license_, technologies, stack, deployment, role, family, flow):
    return {
        "name": name, "group": group, "kind": kind, "ci": ci, "license": license_, "technologies": technologies, "stack": stack,
        "deployment_target": deployment, "role": role, "family": family, "flow": flow,
    }


REPOSITORIES = [
    _r("SYNWAVE-CORE", "platform", "SHARED CONTRACTS", "python", GPL, ["Python", "JSON Schema", "OpenAPI", "Contracts"],
       "Python 3.11+, JSON Schema, OpenAPI 3.1", "Library used by the other repositories", "Domain model, contracts and shared definitions", "Platform",
       [("Schemas", "JSON Schema"), ("SYNWAVE-CORE", "model and checks"), ("Server and services", "consumers")]),
    _r("SYNWAVE-DOCS", "platform", "DOCUMENTATION", "python", GPL, ["Markdown", "Python", "SVG"],
       "Markdown, Python", "Repository documentation", "Public documentation, brand and README generators", "Platform",
       [("Sources", "tools/readme_src"), ("Generators", "README, banners"), ("Every repository", "eight languages")]),
    _r("SYNWAVE-SERVER", "platform", "SERVER", "node-server", GPL, ["TypeScript", "Node.js", "HTTP", "WebSocket", "MQTT"],
       "Node.js 22.13+, TypeScript", "Linux on the compute module", "API, state and orchestration for every client", "Platform",
       [("Clients", "Studio, apps, SDK"), ("SYNWAVE-SERVER", "HTTP, WebSocket, MQTT"), ("Services", "control and signal chain")]),
    _r("SYNWAVE-STUDIO", "platform", "WEB STUDIO", "node-web", GPL, ["React", "TypeScript", "Vite", "Web"],
       "React 19, TypeScript, Vite", "Web browser", "Configuration and operation from a computer", "Clients",
       [("Operator", "web browser"), ("SYNWAVE-STUDIO", "views and languages"), ("SYNWAVE-SERVER", "public API")]),
    _r("SYNWAVE-HMI", "platform", "LOCAL PANEL", "idf", GPL, ["C++17", "ESP-IDF", "ESP32-P4", "USB"],
       "C++17, ESP-IDF 5.5", "ESP32-P4 touch display", "Local console on the equipment", "Clients",
       [("Touch display", "ESP32-P4"), ("SYNWAVE-HMI", "host-tested core"), ("Compute module", "dedicated USB link")]),
    _r("SYNWAVE-HMI-NETWORK", "platform", "NETWORK PANEL", "idf", GPL, ["C++17", "ESP-IDF", "ESP32-P4", "Wi-Fi"],
       "C++17, ESP-IDF 5.5", "ESP32-P4 touch display", "Networked panel for the bench or the wall", "Clients",
       [("Touch panel", "10.1 inch ESP32-P4"), ("SYNWAVE-HMI-NETWORK", "host-tested core"), ("SYNWAVE-SERVER", "public API")]),
    _r("SYNWAVE-ANDROID", "platform", "MOBILE APP", "android", GPL, ["Kotlin", "Jetpack Compose", "Android"],
       "Kotlin, Jetpack Compose", "Android phones and tablets", "Supervision and control from a phone", "Clients",
       [("Phone", "Android"), ("SYNWAVE-ANDROID", "client"), ("SYNWAVE-SERVER", "public API")]),
    _r("SYNWAVE-IOS", "platform", "IPHONE APP", "ios", GPL, ["Swift", "SwiftUI", "iOS"],
       "Swift, SwiftUI", "iPhone and iPad", "Supervision and control from an iPhone", "Clients",
       [("Phone", "iPhone"), ("SYNWAVE-IOS", "client"), ("SYNWAVE-SERVER", "public API")]),
    _r("SYNWAVE-WATCH-ANDROID", "platform", "WATCH APP", "watch", GPL, ["Kotlin", "Wear OS", "Compose"],
       "Kotlin, Compose for Wear OS", "Wear OS watches", "Alerts and summary on the wrist", "Clients",
       [("Watch", "Wear OS"), ("SYNWAVE-WATCH-ANDROID", "alerts and summary"), ("SYNWAVE-SERVER", "public API over HTTPS")]),
    _r("SYNWAVE-MEDIA", "chain", "MEDIA INGEST", "cpp", GPL, ["C++20", "CMake", "Buffers"],
       "C++20", "Linux on the compute module", "Source ingest, buffers, resampling and metadata", "Signal chain",
       [("Sources", "audio and metadata"), ("SYNWAVE-MEDIA", "bounded buffers"), ("SYNWAVE-ENCODER", "samples")]),
    _r("SYNWAVE-ENCODER", "chain", "AUDIO ENCODING", "cpp", GPL, ["C++20", "CMake", "Codecs"],
       "C++20", "Linux on the compute module", "Own encoding engines", "Signal chain",
       [("SYNWAVE-MEDIA", "samples"), ("SYNWAVE-ENCODER", "codec registry"), ("SYNWAVE-MUX", "frames")]),
    _r("SYNWAVE-MUX", "chain", "MULTIPLEXING", "cpp", GPL, ["C++20", "CMake", "DAB", "FM"],
       "C++20", "Linux on the compute module", "Multiplexing per standard", "Signal chain",
       [("SYNWAVE-ENCODER", "frames"), ("SYNWAVE-MUX", "DAB and FM plans"), ("Modulation", "FPGA stage")]),
    _r("SYNWAVE-BROADCAST", "chain", "BROADCAST PLANNING", "rust", GPL, ["Rust", "Cargo", "Scheduling"],
       "Rust stable", "Linux on the compute module", "Scheduling and coordination of services", "Signal chain",
       [("Operator", "schedules"), ("SYNWAVE-BROADCAST", "continuity rules"), ("Server and chain", "by contract")]),
    _r("SYNWAVE-CONTROL", "chain", "HARDWARE CONTROL", "cpp", GPL, ["C++20", "CMake", "HAL", "Simulation"],
       "C++20", "Linux on the compute module", "Hardware abstraction, drivers and supervision", "Signal chain",
       [("Services", "requests"), ("SYNWAVE-CONTROL", "hardware abstraction"), ("Devices", "simulated backend")]),
    _r("SYNWAVE-FPGA", "chain", "FPGA DESIGN", "fpga", CERN, ["SystemVerilog", "Icarus", "Artix-7"],
       "SystemVerilog", "Artix-7 class FPGA", "Real-time signal processing and hardware guards", "Signal chain",
       [("SYNWAVE-CONTROL", "registers"), ("SYNWAVE-FPGA", "safe-by-default logic"), ("Converters", "RF output")]),
    _r("SYNWAVE-RF", "chain", "RF CONTROL", "cpp", GPL, ["C++20", "CMake", "Interlock"],
       "C++20", "Linux on the compute module", "RF profiles, transmit permission and telemetry", "Signal chain",
       [("Operator", "arm request"), ("SYNWAVE-RF", "permission rules"), ("SYNWAVE-CONTROL", "hardware interlock")]),
    _r("SYNWAVE-RF-ANALYZER", "chain", "RF MEASUREMENT", "cpp-python", GPL, ["Python", "C++20", "Measurements"],
       "C++20, Python 3.11+", "Linux on the compute module", "Measurements on a coupled sample", "Signal chain",
       [("Coupled sample", "synthetic today"), ("SYNWAVE-RF-ANALYZER", "level metrics"), ("Server", "results with quality")]),
    _r("SYNWAVE-HARDWARE", "hardware", "CARRIER DESIGN", "python", CERN, ["KiCad", "Carrier", "Design files"],
       "KiCad", "Carrier board", "Carrier board, converters, clocks and interlock design", "Hardware",
       [("Requirements", "gates"), ("SYNWAVE-HARDWARE", "design files"), ("Fabrication", "blocked")]),
    _r("SYNWAVE-PA", "hardware", "POWER AMPLIFIER", "python", CERN, ["KiCad", "RF power", "Thermal"],
       "KiCad, Python", "Amplifier modules", "FM and DAB amplifier, filter and thermal design", "Hardware",
       [("RF output", "low level"), ("SYNWAVE-PA", "FM and DAB stages"), ("Antenna", "through filters")]),
    _r("SYNWAVE-POWER", "hardware", "POWER DISTRIBUTION", "python", CERN, ["KiCad", "DC distribution", "Protection"],
       "KiCad, Python", "Power supplies and rails", "Power distribution, protection and sequencing design", "Hardware",
       [("Supplies", "DC input"), ("SYNWAVE-POWER", "rails and protection"), ("Modules", "carrier and amplifier")]),
    _r("SYNWAVE-FIRMWARE", "hardware", "MODULE FIRMWARE", "cpp", GPL, ["C++17", "CMake", "ESP-IDF", "Simulation"],
       "C++17", "Module microcontrollers", "Firmware of the module controllers", "Firmware",
       [("Module sensors", "simulated"), ("SYNWAVE-FIRMWARE", "freshness and protection"), ("Compute module", "CAN bus")]),
    _r("SYNWAVE-OS", "support", "OPERATING SYSTEM", "python", GPL, ["Linux", "systemd", "Python"],
       "Linux, systemd, Python", "Compute module", "Image, services, update and recovery", "Support",
       [("Base image", "Debian"), ("SYNWAVE-OS", "services and config"), ("Compute module", "first boot")]),
    _r("SYNWAVE-INFRA", "support", "DELIVERY", "python", GPL, ["CI/CD", "Python", "SBOM"],
       "Python, GitHub Actions", "Build and release pipeline", "Packaging, signing, component lists and rollback", "Support",
       [("Build", "GitHub Actions"), ("SYNWAVE-INFRA", "package and hashes"), ("Release", "verified files")]),
    _r("SYNWAVE-TOOLS", "support", "DEVELOPER TOOLS", "python", GPL, ["Python", "Validators"],
       "Python 3.11+", "Developer workstation", "Validators, diagnostics and helpers", "Support",
       [("Checkouts", "manifests"), ("SYNWAVE-TOOLS", "validators"), ("Developer", "report")]),
    _r("SYNWAVE-TEST", "support", "TEST AND SIMULATION", "python", GPL, ["Python", "Simulators", "HIL"],
       "Python 3.11+", "Developer workstation and CI", "Simulators, test vectors and benches", "Testing",
       [("Scenarios", "seeded"), ("SYNWAVE-TEST", "simulators"), ("Components under test", "no hardware")]),
    _r("SYNWAVE-SDK", "support", "CLIENT LIBRARIES", "sdk", GPL, ["Python", "TypeScript", "HTTP API"],
       "Python 3.11+, TypeScript", "Third-party programs", "Client libraries of the public API", "Clients",
       [("Your program", "Python or TypeScript"), ("SYNWAVE-SDK", "client"), ("SYNWAVE-SERVER", "public API")]),
    _r("SYNWAVE-UPDATER", "support", "UPDATER", "updater", GPL, ["Python", "PySide6", "Git", "GitHub"],
       "Python 3.10+, PySide6 optional", "Developer workstation", "Detects, installs and updates the SYNWAVE repositories", "Support",
       [("GitHub", "manifests and signed tags"), ("SYNWAVE-UPDATER", "verify, build, promote"), ("Workspace", "checkouts")]),
]

BY_NAME = {entry["name"]: entry for entry in REPOSITORIES}
