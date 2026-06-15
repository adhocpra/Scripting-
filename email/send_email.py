"""
send_email.py — Automated email sender via Gmail SMTP.

Setup (one-time):
    1. Go to myaccount.google.com → Security → 2-Step Verification → App Passwords
    2. Create an app password for "Mail"
    3. Set environment variables:
         export EMAIL_ADDRESS="you@gmail.com"
         export EMAIL_PASSWORD="your_app_password"

Usage:
    python send_email.py --to friend@email.com --subject "Hello" --body "Hi there"
    python send_email.py --to a@b.com --subject "Report" --body "See attached" --attach report.pdf
    python send_email.py --template welcome --to user@email.com --name "Alice"
"""

import os
import sys
import argparse
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

TEMPLATES = {
    "welcome": {
        "subject": "Welcome, {name}!",
        "body": "Hi {name},\n\nWelcome aboard! Great to have you here.\n\nBest,\nPravat",
    },
    "followup": {
        "subject": "Following up",
        "body": "Hi {name},\n\nJust following up on our previous conversation.\nLet me know if you have any questions.\n\nBest,\nPravat",
    },
    "reminder": {
        "subject": "Quick reminder",
        "body": "Hi {name},\n\nThis is a friendly reminder about our upcoming meeting.\n\nBest,\nPravat",
    },
}


def get_credentials() -> tuple[str, str]:
    address = os.environ.get("EMAIL_ADDRESS")
    password = os.environ.get("EMAIL_PASSWORD")
    if not address or not password:
        print("Error: set EMAIL_ADDRESS and EMAIL_PASSWORD environment variables.")
        print("  export EMAIL_ADDRESS='you@gmail.com'")
        print("  export EMAIL_PASSWORD='your_app_password'")
        sys.exit(1)
    return address, password


def build_message(
    sender: str,
    recipient: str,
    subject: str,
    body: str,
    attachments: list[str],
) -> MIMEMultipart:
    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    for path_str in attachments:
        path = Path(path_str)
        if not path.exists():
            print(f"Warning: attachment not found — {path}")
            continue
        part = MIMEBase("application", "octet-stream")
        part.set_payload(path.read_bytes())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f'attachment; filename="{path.name}"')
        msg.attach(part)

    return msg


def send(msg: MIMEMultipart, sender: str, recipient: str, password: str) -> None:
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.ehlo()
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, recipient, msg.as_string())


def main():
    parser = argparse.ArgumentParser(description="Send email via Gmail")
    parser.add_argument("--to", required=True, help="Recipient email address")
    parser.add_argument("--subject", help="Email subject")
    parser.add_argument("--body", help="Email body text")
    parser.add_argument("--attach", nargs="*", default=[], help="File paths to attach")
    parser.add_argument("--template", choices=TEMPLATES.keys(), help="Use a built-in template")
    parser.add_argument("--name", default="", help="Recipient name (used in templates)")
    args = parser.parse_args()

    sender, password = get_credentials()

    if args.template:
        tmpl = TEMPLATES[args.template]
        subject = tmpl["subject"].format(name=args.name)
        body = tmpl["body"].format(name=args.name)
    else:
        if not args.subject or not args.body:
            print("Error: --subject and --body are required unless using --template")
            sys.exit(1)
        subject = args.subject
        body = args.body

    msg = build_message(sender, args.to, subject, body, args.attach)

    print(f"Sending to {args.to} ...")
    try:
        send(msg, sender, args.to, password)
        print(f"Sent: '{subject}'")
    except smtplib.SMTPAuthenticationError:
        print("Authentication failed. Check your app password.")
        sys.exit(1)
    except smtplib.SMTPException as e:
        print(f"SMTP error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
