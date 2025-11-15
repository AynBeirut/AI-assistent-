# AynBeirut Branding Integration Guide

Store all brand assets (logos, color references, typography samples) in `assets/brand/`.

## Folder Layout
```
assets/brand/
  logo-primary.png        # Main logo (transparent background, full-color)
  logo-primary.svg        # Scalable vector version
  logo-monochrome.svg     # Single color variant (for dark/light backgrounds)
  favicon.ico             # 32x32 or 48x48 favicon
  favicon.svg             # Vector favicon (preferred if supported)
  palette.json            # Machine-readable color palette
  typography.md           # Font usage guidelines
  usage-examples/         # Screenshots or mockups
```

## Where To Place Files
- Put raw assets under `assets/brand/`
- Do NOT put large PSD/AI files in the repo; store them externally unless needed.
- Use `palette.json` for programmatic access to brand colors (e.g., UI theming).

## Referencing the Logo
- Front-end (future chat UI): import from `/assets/brand/logo-primary.svg`
- API responses (if needed for meta info): do NOT embed binary; expose a CDN or static URL.
- README badges: use a compressed PNG or SVG with width ≤ 240px.

## Adding the Color Palette
Create `palette.json` (example below):
```json
{
  "primary": "#F5C542",
  "primaryDark": "#C49A28",
  "accent": "#A85D2D",
  "neutralLight": "#F8F7F5",
  "neutralDark": "#2B2B2B",
  "success": "#2E8B57",
  "warning": "#D97706",
  "error": "#C0392B"
}
```
Replace hex codes with actual brand colors if different.

## Fonts
Create `typography.md`:
```
# Typography
Primary Font: <Insert Name> (e.g., 'Poppins')
Fallbacks: 'Helvetica Neue', Arial, sans-serif
Weights: 400 (Regular), 500 (Medium), 600 (SemiBold)
Usage:
- Headings (H1-H2): SemiBold
- Subheadings (H3-H4): Medium
- Body: Regular
- Emphasis: Medium italic
```

## Favicon Setup
Add `favicon.ico` and optionally `favicon.svg` then reference in future web UI:
```html
<link rel="icon" type="image/svg+xml" href="/assets/brand/favicon.svg" />
<link rel="alternate icon" type="image/x-icon" href="/assets/brand/favicon.ico" />
```

## Git Guidance
- Keep SVGs optimized (use SVGO)
- Prefer SVG over PNG for logos
- Avoid embedding base64 logo blobs in code
- Large marketing assets belong outside the code repo

## Next Steps
1. Drop your logo files into `assets/brand/`
2. Add `palette.json` with your actual colors
3. Add `typography.md` describing font usage
4. (Optional) Create `usage-examples/` with sample UI screenshots

Once assets are added, we can:
- Build a themed chat UI component
- Auto-inject brand colors into generated HTML/email quotes
- Validate color contrast for accessibility

## Automation Hook (Optional)
If you later build a front-end, create a small loader:
```python
import json, pathlib
PALETTE_PATH = pathlib.Path("assets/brand/palette.json")
COLORS = json.loads(PALETTE_PATH.read_text()) if PALETTE_PATH.exists() else {}
```
Then pass `COLORS` into template renderers.

---
**Tip:** Commit only optimized, production-ready assets.
