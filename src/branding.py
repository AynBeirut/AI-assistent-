"""Branding loader: colors and logo utilities.

Loads palette.json from assets/brand and provides helper functions.
If palette.json is missing or incomplete, can attempt to extract colors
from the primary logo (PNG) using ColorThief.
"""
from __future__ import annotations

import json
import logging
import os
from pathlib import Path
from typing import Dict, Optional, List, Tuple

try:
    from colorthief import ColorThief  # type: ignore
    from PIL import Image  # noqa: F401  # ensure Pillow is installed
    _HAS_COLOR_TOOLS = True
except Exception:
    _HAS_COLOR_TOOLS = False

logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[1]
BRAND_DIR = ROOT / "assets" / "brand"
PALETTE_PATH = BRAND_DIR / "palette.json"
LOGO_PNG = BRAND_DIR / "logo-primary.png"
LOGO_SVG = BRAND_DIR / "logo-primary.svg"

DEFAULT_PALETTE: Dict[str, str] = {
    "primary": "#F5C542",
    "primaryDark": "#C49A28",
    "accent": "#A85D2D",
    "neutralLight": "#F8F7F5",
    "neutralDark": "#2B2B2B",
    "success": "#2E8B57",
    "warning": "#D97706",
    "error": "#C0392B",
}


def _rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    return "#%02x%02x%02x" % rgb


def load_palette() -> Dict[str, str]:
    """Load brand color palette from palette.json, with fallbacks.

    Returns a dictionary of color names to hex values.
    """
    # 1) Try to load palette.json
    if PALETTE_PATH.exists():
        try:
            data = json.loads(PALETTE_PATH.read_text(encoding="utf-8"))
            # Validate hex-like strings
            valid = {k: v for k, v in data.items() if isinstance(v, str) and v.startswith("#") and len(v) in (4, 7)}
            if valid:
                return valid
        except Exception as e:
            logger.warning(f"Failed to load palette.json: {e}")

    # 2) Try to extract from logo if available and tools installed
    if _HAS_COLOR_TOOLS and LOGO_PNG.exists():
        try:
            thief = ColorThief(str(LOGO_PNG))
            dominant = thief.get_color(quality=1)
            palette: List[Tuple[int, int, int]] = thief.get_palette(color_count=6, quality=1)
            # Build simple mapping
            colors = {
                "primary": _rgb_to_hex(dominant),
            }
            # Assign additional palette slots if available
            slots = ["primaryDark", "accent", "neutralLight", "neutralDark"]
            for slot, rgb in zip(slots, palette[1:]):
                colors[slot] = _rgb_to_hex(rgb)
            logger.info("Generated palette from logo-primary.png")
            return {**DEFAULT_PALETTE, **colors}
        except Exception as e:
            logger.warning(f"Color extraction failed: {e}")

    # 3) Fallback to defaults
    return DEFAULT_PALETTE.copy()


def get_logo_path(prefer_svg: bool = True) -> Optional[Path]:
    """Return path to the preferred logo file if it exists."""
    if prefer_svg and LOGO_SVG.exists():
        return LOGO_SVG
    if LOGO_PNG.exists():
        return LOGO_PNG
    return None


def get_logo_base64() -> Optional[str]:
    """Return base64 data URI for small PNG logo (<= 200KB)."""
    import base64
    logo = LOGO_PNG
    if not logo.exists():
        return None
    try:
        if logo.stat().st_size > 200 * 1024:
            logger.info("Logo too large to embed as base64; skipping inline embed")
            return None
        b64 = base64.b64encode(logo.read_bytes()).decode("ascii")
        return f"data:image/png;base64,{b64}"
    except Exception as e:
        logger.warning(f"Failed to base64-encode logo: {e}")
        return None
