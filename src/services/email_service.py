"""Email sending service with SendGrid integration.

Falls back gracefully if API key missing or sendgrid package not installed.
"""
from __future__ import annotations

from typing import Optional, Tuple
from src.config import settings

try:
    from sendgrid import SendGridAPIClient
    from sendgrid.helpers.mail import Mail
    _SENDGRID_AVAILABLE = True
except ImportError:  # pragma: no cover
    _SENDGRID_AVAILABLE = False


def send_email(
    to_email: str,
    subject: str,
    html_content: str,
    plain_fallback: Optional[str] = None,
) -> Tuple[bool, Optional[str]]:
    """Send an email using SendGrid if configured.

    Returns: (sent: bool, error: Optional[str])
    """
    api_key = settings.sendgrid_api_key
    if not api_key:
        return False, "SENDGRID_API_KEY missing"
    if not _SENDGRID_AVAILABLE:
        return False, "sendgrid package not installed"

    from_email = settings.mail_from_email or settings.support_email
    from_name = settings.mail_from_name or "AynBeirut"

    # Construct mail object
    message = Mail(
        from_email=(from_email, from_name),
        to_emails=to_email,
        subject=subject,
        html_content=html_content,
        plain_text_content=plain_fallback or subject,
    )

    try:
        sg = SendGridAPIClient(api_key)
        resp = sg.send(message)
        if 200 <= resp.status_code < 300:
            return True, None
        return False, f"SendGrid responded with status {resp.status_code}"
    except Exception as e:  # pragma: no cover
        return False, str(e)
