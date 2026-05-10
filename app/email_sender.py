import logging
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import Settings
from app.retry import retry

logger = logging.getLogger("daily_agent")


def get_receivers() -> list[str]:
    receivers = Settings.EMAIL_RECEIVERS.split(",")
    return [email.strip() for email in receivers if email.strip()]


def build_email_message(receiver: str, report_text: str) -> MIMEMultipart:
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
    msg["To"] = receiver

    part = MIMEText(html_body, "html", "utf-8")
    msg.attach(part)

    return msg


@retry(max_attempts=3, base_delay=2)
def _send_single_email(receiver: str, msg: MIMEMultipart):
    with smtplib.SMTP(Settings.EMAIL_SMTP_SERVER, Settings.EMAIL_SMTP_PORT) as server:
        server.starttls()
        server.login(Settings.EMAIL_SENDER, Settings.EMAIL_PASSWORD)
        server.sendmail(Settings.EMAIL_SENDER, receiver, msg.as_string())
    logger.info("邮件已发送给：%s", receiver)


def send_email(report_text: str):
    receivers = get_receivers()

    if not receivers:
        raise ValueError("没有配置收件人，请在 .env 中设置 EMAIL_RECEIVERS")

    for receiver in receivers:
        msg = build_email_message(receiver, report_text)
        _send_single_email(receiver, msg)
