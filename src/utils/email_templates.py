"""HTML email & quote generation utilities that apply brand colors.

Usage:
    from src.utils.email_templates import build_quote_email
    html = build_quote_email(products=[...], customer_name="...")
"""
from __future__ import annotations

from typing import List, Dict, Optional
from datetime import datetime
from ..branding import load_palette, get_logo_base64, get_logo_path

_palette = load_palette()
_logo_b64 = get_logo_base64()
_logo_path = get_logo_path()

PRIMARY = _palette.get("primary", "#F5C542")
ACCENT = _palette.get("accent", "#A85D2D")
TEXT = _palette.get("neutralDark", "#2B2B2B")
BG = _palette.get("neutralLight", "#F8F7F5")


def _logo_img_tag() -> str:
    if _logo_b64:
        return f'<img src="{_logo_b64}" alt="Logo" style="height:48px;" />'
    if _logo_path:
        # Reference relative path (consumer must serve static or replace)
        return f'<img src="/static/{_logo_path.name}" alt="Logo" style="height:48px;" />'
    return ""


def build_quote_email(
    products: List[Dict[str, str]],
    customer_name: str,
    support_email: str = "support@aynbeirut.com",
    currency: str = "$",
    footer_note: Optional[str] = None,
) -> str:
    """Generate a branded HTML quote email.

    products: list of dicts with keys: name, sku, price, description
    """
    total = 0.0
    product_rows = []

    for p in products:
        price_raw = p.get("price", "0").replace(currency, "").strip()
        try:
            price_val = float(price_raw)
        except ValueError:
            price_val = 0.0
        total += price_val
        product_rows.append(
            f"<tr>"
            f"<td style='padding:8px;border-bottom:1px solid {PRIMARY};font-weight:600'>{p.get('name','')}</td>"
            f"<td style='padding:8px;border-bottom:1px solid {PRIMARY};'>{p.get('sku','')}</td>"
            f"<td style='padding:8px;border-bottom:1px solid {PRIMARY};text-align:right'>{currency}{price_val:,.2f}</td>"
            f"<td style='padding:8px;border-bottom:1px solid {PRIMARY};font-size:12px;color:{TEXT};'>{p.get('description','')}</td>"
            f"</tr>"
        )

    footer_note = footer_note or "Prices are subject to availability and may change before confirmation."

    html = f"""
<!DOCTYPE html>
<html lang='en'>
<head>
  <meta charset='UTF-8' />
  <title>Quote for {customer_name}</title>
</head>
<body style="font-family:'Helvetica Neue',Arial,sans-serif;background:{BG};color:{TEXT};margin:0;padding:0;">
  <div style="max-width:680px;margin:0 auto;padding:24px;">
    <header style="display:flex;align-items:center;gap:16px;margin-bottom:24px;">
      {_logo_img_tag()}
      <div>
        <h1 style="margin:0;font-size:22px;color:{ACCENT};">Personalized Quote</h1>
        <p style="margin:4px 0 0;font-size:14px;color:{TEXT};">Prepared for {customer_name} on {datetime.utcnow().strftime('%Y-%m-%d')}</p>
      </div>
    </header>

    <section style="background:#fff;border:1px solid {PRIMARY};border-radius:8px;overflow:hidden;">
      <table style="width:100%;border-collapse:collapse;font-size:14px;">
        <thead style="background:{PRIMARY};color:#000;">
          <tr>
            <th style='padding:8px;text-align:left;'>Product</th>
            <th style='padding:8px;text-align:left;'>SKU</th>
            <th style='padding:8px;text-align:right;'>Price</th>
            <th style='padding:8px;text-align:left;'>Description</th>
          </tr>
        </thead>
        <tbody>
          {''.join(product_rows)}
        </tbody>
      </table>
      <div style="padding:16px;font-weight:600;text-align:right;border-top:2px solid {PRIMARY};">
        Subtotal: {currency}{total:,.2f}
      </div>
    </section>

    <section style="margin-top:24px;">
      <p style="font-size:14px;line-height:1.5;">If you'd like to proceed with these items, simply reply to this email or contact our team. We can reserve stock and arrange secure payment and shipping.</p>
      <p style="font-size:13px;color:{ACCENT};font-weight:600;">Need adjustments? Let us know your preferred style, budget, or occasion details.</p>
    </section>

    <footer style="margin-top:32px;padding-top:16px;font-size:12px;color:{TEXT};border-top:1px solid {PRIMARY};">
      <p style="margin:0;">Support: <a href="mailto:{support_email}" style="color:{ACCENT};text-decoration:none;">{support_email}</a></p>
      <p style="margin:4px 0 0;opacity:0.8;">{footer_note}</p>
    </footer>
  </div>
</body>
</html>
"""
    return html


def build_branded_system_suffix() -> str:
    """Return a short text fragment describing brand styling for the LLM."""
    lines = [
        "Brand Color Guidelines:",
        f"Primary color: {_palette.get('primary')}",
        f"Accent color: {_palette.get('accent')}",
        f"Neutral light: {_palette.get('neutralLight')}",
        f"Neutral dark text: {_palette.get('neutralDark')}",
        "When generating HTML or styled text: use primary for headers/borders, accent for emphasis, neutralLight for backgrounds, neutralDark for body text.",
        "Avoid overly saturated blocks; maintain readability and accessibility.",
    ]
    return "\n".join(lines)
