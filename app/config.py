import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
    DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
    DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

    TIANAPI_KEY = os.getenv("TIANAPI_KEY")
    TIANAPI_BASE_URL = os.getenv("TIANAPI_BASE_URL", "https://apis.tianapi.com")
    TIANAPI_NEWS_TYPE = os.getenv("TIANAPI_NEWS_TYPE", "guonei")
    TIANAPI_NEWS_NUM = int(os.getenv("TIANAPI_NEWS_NUM", "5"))

    TIANWEATHER_API_KEY = os.getenv("TIANWEATHER_API_KEY")
    CITY = os.getenv("CITY", "101020600")
    TYPE = os.getenv("TYPE", "1")

    EMAIL_SMTP_SERVER = os.getenv("EMAIL_SMTP_SERVER")
    EMAIL_SMTP_PORT = int(os.getenv("EMAIL_SMTP_PORT", "587"))
    EMAIL_SENDER = os.getenv("EMAIL_SENDER")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
    EMAIL_RECEIVERS = os.getenv("EMAIL_RECEIVERS", "")

    REPORT_LANGUAGE = os.getenv("REPORT_LANGUAGE", "zh-CN")