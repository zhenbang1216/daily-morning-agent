import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import Settings


def send_email(report_text: str):
    subject = "每日 AI 晨报"

    html_body = f"""
    <html>
    <body style="font-family: Arial, sans-serif; line-height: 1.8;">
        <h2>每日 AI 晨报</h2>
        <pre style="white-space: pre-wrap; font-family: Arial, sans-serif;">{report_text}</pre>
    </body>
    </html>
    """

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = Settings.EMAIL_SENDER
    msg["To"] = Settings.EMAIL_RECEIVER

    part = MIMEText(html_body, "html", "utf-8")
    msg.attach(part)

    with smtplib.SMTP(Settings.EMAIL_SMTP_SERVER, Settings.EMAIL_SMTP_PORT) as server:
        server.starttls()
        server.login(Settings.EMAIL_SENDER, Settings.EMAIL_PASSWORD)
        server.sendmail(
            Settings.EMAIL_SENDER,
            Settings.EMAIL_RECEIVER,
            msg.as_string()
        )