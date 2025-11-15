"""Quick script to show branding configuration."""
from src.branding import load_palette
from src.utils.email_templates import build_branded_system_suffix

print("\n=== Brand Palette Loaded ===")
palette = load_palette()
for key, value in palette.items():
    print(f"  {key:15}: {value}")

print("\n=== Brand Styling Suffix (first 300 chars) ===")
suffix = build_branded_system_suffix()
print(suffix[:300] + "...")

print("\n✓ Branding integration working!")
