import os
from dotenv import load_dotenv

load_dotenv()

# 必须配置的字段列表
_REQUIRED_FIELDS = [
    "DEEPSEEK_API_KEY",
    "TIANAPI_KEY",
    "TIANWEATHER_API_KEY",
    "EMAIL_SMTP_SERVER",
    "EMAIL_SENDER",
    "EMAIL_PASSWORD",
    "EMAIL_RECEIVERS",
]


def _get_int(key: str, default: int) -> int:
    try:
        return int(os.getenv(key, str(default)))
    except ValueError:
        return default


class Settings:
    DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
    DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
    DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

    TIANAPI_KEY = os.getenv("TIANAPI_KEY", "")
    TIANAPI_BASE_URL = os.getenv("TIANAPI_BASE_URL", "https://apis.tianapi.com")
    TIANAPI_NEWS_TYPE = os.getenv("TIANAPI_NEWS_TYPE", "toutiaohot")
    TIANAPI_NEWS_NUM = _get_int("TIANAPI_NEWS_NUM", 10)

    TIANWEATHER_API_KEY = os.getenv("TIANWEATHER_API_KEY", "")
    TIANWEATHER_BASE_URL = os.getenv("TIANWEATHER_BASE_URL", "https://apis.tianapi.com")
    CITY = os.getenv("CITY", "101020600")
    TYPE = os.getenv("TYPE", "1")

    EMAIL_SMTP_SERVER = os.getenv("EMAIL_SMTP_SERVER", "")
    EMAIL_SMTP_PORT = _get_int("EMAIL_SMTP_PORT", 587)
    EMAIL_SENDER = os.getenv("EMAIL_SENDER", "")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "")
    EMAIL_RECEIVERS = os.getenv("EMAIL_RECEIVERS", "")

    REPORT_LANGUAGE = os.getenv("REPORT_LANGUAGE", "zh-CN")


def validate_config():
    """验证必填配置项，缺失则抛出 ValueError"""
    missing = []
    for field in _REQUIRED_FIELDS:
        if not getattr(Settings, field, "").strip():
            missing.append(field)
    if missing:
        raise ValueError(
            f"以下必填配置项为空，请在 .env 文件中设置：\n  " + "\n  ".join(missing)
        )
