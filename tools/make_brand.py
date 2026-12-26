#!/usr/bin/env python3
# =============================================================================
# SYNWAVE - tools/make_brand.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""Draws the SYNWAVE brand: the banner and icon of every repository, the banner of the ecosystem and the map of the family.

The colours are white, silver, red and black. The emblem is the DT monogram of Digit@lion Technologies with its radio arcs, redrawn here as SVG paths.

    python tools/make_brand.py            # writes the pictures into every repository next to this one
    python tools/make_brand.py --check    # exit 1 when a picture differs from what would be written
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import GROUPS, REPOSITORIES  # noqa: E402

DOCS = Path(__file__).resolve().parent.parent
ROOT = DOCS.parent

BLACK, SURFACE, SILVER_DARK, SILVER, SILVER_LIGHT, WHITE = "#0B0B0D", "#16171A", "#5E656E", "#9BA1A8", "#D8DDE4", "#FFFFFF"
RED, RED_BRIGHT, RED_DEEP = "#D90429", "#FF2A3C", "#8B0000"
SANS = "'Montserrat','Segoe UI',Roboto,Arial,sans-serif"

LETTER_D = ("M 518 148 L 606 148 C 656 148, 678 176, 667 228 L 656 278 C 645 328, 612 348, 560 348 L 494 348 L 526 202 L 568 202 L 547 302 "
            "L 574 302 C 598 302, 612 290, 618 262 L 626 226 C 632 198, 622 188, 598 188 L 538 188 Z")
LETTER_T = "M 656 148 L 838 148 L 828 190 L 760 190 L 726 348 L 680 348 L 714 190 L 646 190 Z"
RING_TOP = ("M 480 315 C 402 292, 398 205, 515 152 C 625 102, 775 105, 825 162 C 852 192, 845 232, 818 258 C 832 222, 828 185, 795 162 "
            "C 742 126, 610 132, 515 178 C 435 216, 432 278, 492 298 Z")
RING_BOTTOM = ("M 488 188 C 405 245, 395 335, 495 352 C 585 367, 725 332, 798 272 C 815 258, 825 242, 830 225 C 812 248, 788 268, 755 284 "
               "C 675 322, 565 335, 505 316 C 455 300, 456 242, 508 198 Z")
ARCS = (
    "M 822 106 C 864 134, 878 188, 852 242 C 866 192, 852 146, 816 116 Z",
    "M 868 72 C 924 112, 942 188, 904 264 C 924 194, 906 128, 860 84 Z",
    "M 914 38 C 986 90, 1008 188, 956 286 C 984 196, 962 110, 904 52 Z",
)

DEFS = f"""  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{SURFACE}"/><stop offset="0.55" stop-color="{BLACK}"/><stop offset="1" stop-color="{BLACK}"/></linearGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{RED}" stop-opacity="0.45"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
    <linearGradient id="silver" x1="0" y1="0" x2="0.2" y2="1"><stop offset="0" stop-color="{WHITE}"/><stop offset="0.35" stop-color="#EBEFF3"/><stop offset="0.65" stop-color="#B2BAC2"/><stop offset="0.85" stop-color="#F5F7F9"/><stop offset="1" stop-color="#8F98A3"/></linearGradient>
    <linearGradient id="bevel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#646B73"/><stop offset="1" stop-color="#191B20"/></linearGradient>
    <linearGradient id="crimson" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF5464"/><stop offset="0.35" stop-color="#E60017"/><stop offset="0.7" stop-color="#94000C"/><stop offset="1" stop-color="{RED_BRIGHT}"/></linearGradient>
    <linearGradient id="redline" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{RED_DEEP}" stop-opacity="0.15"/><stop offset="0.5" stop-color="{RED_BRIGHT}"/><stop offset="1" stop-color="{RED_DEEP}" stop-opacity="0.15"/></linearGradient>
    <pattern id="dots" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="4.5" cy="4.5" r="1" fill="{RED}" fill-opacity="0.16"/></pattern>
  </defs>"""


def emblem(x: float, y: float, scale: float) -> str:
    """The monogram with its ring and arcs, its box (400..1000 by 38..352) placed with the top left corner at (x, y)."""
    arcs = "".join(
        f'<path d="{d}" fill="url(#crimson)"><animate attributeName="opacity" values="0.25;1;0.25" dur="2.8s" begin="{index * 0.6:g}s" repeatCount="indefinite"/></path>'
        for index, d in enumerate(ARCS))
    return (f'<g transform="translate({x - 400 * scale:g} {y - 38 * scale:g}) scale({scale:g})">'
            f'<path d="{RING_TOP}" fill="url(#crimson)"/><path d="{RING_BOTTOM}" fill="url(#crimson)"/>'
            f'<g fill="url(#bevel)" transform="translate(6 7)"><path d="{LETTER_D}"/><path d="{LETTER_T}"/></g>'
            f'<g fill="url(#silver)"><path d="{LETTER_D}"/><path d="{LETTER_T}"/></g>{arcs}</g>')


def frame(width: int, height: int) -> str:
    w, h = width - 10, height - 10
    return (f'<rect x="10" y="10" width="{width - 20}" height="{height - 20}" rx="6" fill="none" stroke="{SILVER_DARK}" stroke-opacity="0.7"/>'
            f'<path d="M10 36V10H36 M{w - 26} 10H{w}V36 M10 {h - 26}V{h}H36 M{w - 26} {h}H{w}V{h - 26}" fill="none" stroke="{RED_BRIGHT}" stroke-width="3"/>')


def wave(y: float, width: int) -> str:
    step = width / 6
    path = f"M0 {y:g}" + "".join(f" q {step / 4:g} -9 {step / 2:g} 0 t {step / 2:g} 0" for _ in range(6))
    return (f'<path d="{path}" fill="none" stroke="url(#redline)" stroke-width="1.6" stroke-dasharray="120 14">'
            '<animate attributeName="stroke-dashoffset" values="268;0" dur="6s" repeatCount="indefinite"/></path>')


def pill_width(text: str) -> int:
    return int(len(text) * 6.8) + 36


def name_size(name: str) -> int:
    return 52 if len(name) <= 16 else int(52 - (len(name) - 16) * 2.2)


def document(width: int, height: int, title: str, body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" role="img">\n'
            f'  <title>{html.escape(title)}</title>\n{DEFS}\n'
            f'  <rect width="{width}" height="{height}" fill="url(#bg)"/>\n  <rect width="{width}" height="{height}" fill="url(#dots)"/>\n'
            f'{body}\n</svg>\n')


def maturity_of(name: str) -> str:
    """The maturity in the manifest of the repository; scaffolding when it is not next to this one."""
    manifest = ROOT / name / "synwave.project.json"
    return json.loads(manifest.read_text(encoding="utf-8"))["maturity"] if manifest.is_file() else "scaffolding"


def banner(entry: dict) -> str:
    name, kind = entry["name"], entry["kind"]
    label = f"SYNWAVE \u00b7 {kind}"
    pills, x = [], 0
    for index, item in enumerate(entry["technologies"][:4]):
        text = item.upper()
        width = pill_width(text)
        colour = RED_BRIGHT if index % 2 == 0 else SILVER_LIGHT
        pills.append(f'<rect x="{x}" y="0" width="{width}" height="22" rx="11" fill="{SURFACE}" stroke="{SILVER_DARK}"/>'
                     f'<circle cx="{x + 12}" cy="11" r="4" fill="{colour}"/>'
                     f'<text x="{x + 23}" y="15" font-family="{SANS}" font-weight="600" font-size="10" fill="{SILVER_LIGHT}">{html.escape(text)}</text>')
        x += width + 10
    body = "\n".join((
        '  <ellipse cx="190" cy="150" rx="200" ry="135" fill="url(#glow)"/>',
        "  " + frame(1200, 300),
        "  " + wave(270, 1200),
        "  " + emblem(62, 76, 0.45),
        f'  <line x1="366" y1="56" x2="366" y2="244" stroke="{RED}" stroke-width="2" opacity="0.85"/>',
        '  <g transform="translate(394 0)">',
        f'    <rect x="0" y="62" width="{int(len(label) * 9.9) + 28}" height="24" rx="4" fill="{RED}" fill-opacity="0.18" stroke="{RED}"/>',
        f'    <text x="12" y="78" font-family="{SANS}" font-weight="700" font-size="11" fill="{WHITE}" letter-spacing="2.4">{html.escape(label)}</text>',
        f'    <text x="0" y="146" font-family="{SANS}" font-weight="800" font-size="{name_size(name)}" fill="url(#silver)" letter-spacing="3">{html.escape(name)}</text>',
        f'    <text x="0" y="182" font-family="{SANS}" font-weight="700" font-size="20" fill="{RED_BRIGHT}" letter-spacing="4">{html.escape(GROUPS[entry["group"]])}</text>',
        f'    <text x="0" y="210" font-family="{SANS}" font-weight="500" font-size="12" fill="{SILVER}" letter-spacing="1.5">{html.escape("  /  ".join(t.upper() for t in entry["technologies"]))}</text>',
        '    <g transform="translate(0 226)">' + "".join(pills) + "</g>",
        "  </g>",
        f'  <g transform="translate(1030 30)"><rect x="0" y="0" width="140" height="24" rx="12" fill="{BLACK}" stroke="{SILVER_DARK}"/>'
        f'<circle cx="16" cy="12" r="4" fill="{RED_BRIGHT}"><animate attributeName="opacity" values="0.3;1;0.3" dur="1.6s" repeatCount="indefinite"/></circle>'
        f'<text x="29" y="16" font-family="monospace" font-weight="700" font-size="11" fill="{SILVER_LIGHT}">{maturity_of(name).upper()}</text></g>',
    ))
    return document(1200, 300, f"{name} - SYNWAVE", body)


def icon() -> str:
    body = "\n".join((
        '  <circle cx="128" cy="128" r="124" fill="url(#glow)"/>',
        f'  <rect x="6" y="6" width="244" height="244" rx="40" fill="none" stroke="{SILVER_DARK}" stroke-width="3"/>',
        "  " + emblem(20, 72, 0.36),
    ))
    return document(256, 256, "SYNWAVE icon", body)


def ecosystem_banner() -> str:
    body = "\n".join((
        '  <ellipse cx="640" cy="170" rx="470" ry="190" fill="url(#glow)"/>',
        "  " + frame(1280, 520),
        "  " + wave(318, 1280),
        "  " + emblem(505, 44, 0.45),
        f'  <text x="640" y="288" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="84" fill="url(#silver)" letter-spacing="14">SYN<tspan fill="{RED_BRIGHT}">WAVE</tspan></text>',
        f'  <text x="640" y="358" text-anchor="middle" font-family="{SANS}" font-weight="500" font-size="22" fill="{SILVER_LIGHT}" letter-spacing="7">DIGITAL BROADCAST ECOSYSTEM</text>',
        f'  <line x1="200" y1="386" x2="1080" y2="386" stroke="url(#redline)" stroke-width="2.4"/>',
        f'  <text x="640" y="424" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="30" fill="{WHITE}" letter-spacing="3">FM  \u00b7  DAB</text>',
        f'  <text x="640" y="468" text-anchor="middle" font-family="{SANS}" font-weight="500" font-size="15" fill="{SILVER}" letter-spacing="4">EXCITER  /  CONTROL  /  MEASUREMENT  /  TOOLS</text>',
    ))
    return document(1280, 520, "SYNWAVE ecosystem", body)


def family() -> str:
    body = ["  " + frame(1200, 640),
            f'  <text x="600" y="58" text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="30" fill="url(#silver)" letter-spacing="8">SYNWAVE FAMILY</text>',
            f'  <line x1="260" y1="76" x2="940" y2="76" stroke="url(#redline)" stroke-width="2"/>']
    for column, (key, title) in enumerate(GROUPS.items()):
        x = 36 + column * 285
        body.append(f'  <rect x="{x}" y="96" width="273" height="504" rx="10" fill="{SURFACE}" stroke="{SILVER_DARK}"/>')
        body.append(f'  <rect x="{x}" y="96" width="273" height="4" rx="2" fill="{RED}"/>')
        body.append(f'  <text x="{x + 136}" y="128" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="11" fill="{RED_BRIGHT}" letter-spacing="1.5">{title}</text>')
        for row, entry in enumerate(e for e in REPOSITORIES if e["group"] == key):
            y = 146 + row * 50
            body.append(f'  <rect x="{x + 12}" y="{y}" width="249" height="42" rx="6" fill="{BLACK}" stroke="{SILVER_DARK}" stroke-opacity="0.6"/>')
            body.append(f'  <text x="{x + 24}" y="{y + 18}" font-family="{SANS}" font-weight="700" font-size="13" fill="{WHITE}">{entry["name"]}</text>')
            body.append(f'  <text x="{x + 24}" y="{y + 33}" font-family="{SANS}" font-size="10" fill="{SILVER}">{entry["kind"]}</text>')
    return document(1200, 640, "SYNWAVE family", "\n".join(body))


def assets() -> dict[Path, str]:
    out: dict[Path, str] = {}
    mark = icon()
    for entry in REPOSITORIES:
        folder = ROOT / entry["name"] / "images"
        out[folder / "SYNWAVE_BANNER.svg"] = banner(entry)
        out[folder / "SYNWAVE_ICON.svg"] = mark
    out[DOCS / "brand" / "SYNWAVE_ECOSYSTEM_BANNER.svg"] = ecosystem_banner()
    out[DOCS / "brand" / "SYNWAVE_ICON.svg"] = mark
    out[DOCS / "images" / "SYNWAVE_FAMILY.svg"] = family()
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    stale = []
    for path, text in assets().items():
        current = path.read_text(encoding="utf-8") if path.is_file() else None
        if current == text:
            continue
        stale.append(path.relative_to(ROOT).as_posix())
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
    if check and stale:
        print("BRAND=FAIL " + ", ".join(stale[:10]))
        return 1
    print(f"BRAND=PASS written={0 if check else len(stale)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
