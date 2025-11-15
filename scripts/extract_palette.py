"""Extract a color palette from assets/brand/logo-primary.png and write palette.json.

Usage (PowerShell):
    .\.venv\Scripts\Activate; python scripts/extract_palette.py
"""
from __future__ import annotations

import json
from pathlib import Path
from colorthief import ColorThief

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / "assets" / "brand"
LOGO = BRAND / "logo-primary.png"
OUT = BRAND / "palette.json"

DEFAULT = {
    "primary": "#F5C542",
    "primaryDark": "#C49A28",
    "accent": "#A85D2D",
    "neutralLight": "#F8F7F5",
    "neutralDark": "#2B2B2B",
}


def rgb_to_hex(rgb):
    return "#%02x%02x%02x" % tuple(rgb)


def main():
    if not LOGO.exists():
        print(f"Logo not found at {LOGO}. Place 'logo-primary.png' in assets/brand and try again.")
        return
    thief = ColorThief(str(LOGO))
    dominant = thief.get_color(quality=1)
    palette = thief.get_palette(color_count=6, quality=1)

    colors = {
        "primary": rgb_to_hex(dominant),
    }
    slots = ["primaryDark", "accent", "neutralLight", "neutralDark"]
    for slot, rgb in zip(slots, palette[1:]):
        colors[slot] = rgb_to_hex(rgb)

    result = {**DEFAULT, **colors}
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Wrote palette to {OUT}")


if __name__ == "__main__":
    main()
