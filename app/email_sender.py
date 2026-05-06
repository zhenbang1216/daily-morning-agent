import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import Settings


def get_receivers():
    receivers = Settings.EMAIL_RECEIVERS.split(",")
    return [email.strip() for email in receivers if email.strip()]


def build_email_message(receiver: str, report_text: str):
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


def send_email(report_text: str):
    receivers = get_receivers()

    if not receivers:
        raise ValueError("没有配置收件人，请在 .env 中设置 EMAIL_RECEIVERS")

    with smtplib.SMTP(Settings.EMAIL_SMTP_SERVER, Settings.EMAIL_SMTP_PORT) as server:
        server.starttls()
        server.login(Settings.EMAIL_SENDER, Settings.EMAIL_PASSWORD)

        for receiver in receivers:
            msg = build_email_message(receiver, report_text)
            server.sendmail(
                Settings.EMAIL_SENDER,
                receiver,
                msg.as_string()
            )
            print(f"邮件已发送给：{receiver}")