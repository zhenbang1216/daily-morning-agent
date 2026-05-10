import os
from unittest import mock

import pytest
from app.config import validate_config


def test_validate_config_missing_all():
    with mock.patch("app.config.Settings") as mock_settings:
        for field in [
            "DEEPSEEK_API_KEY", "TIANAPI_KEY", "TIANWEATHER_API_KEY",
            "EMAIL_SMTP_SERVER", "EMAIL_SENDER", "EMAIL_PASSWORD", "EMAIL_RECEIVERS",
        ]:
            setattr(mock_settings, field, "")
        with pytest.raises(ValueError, match="必填配置项为空"):
            validate_config()


def test_validate_config_all_present():
    with mock.patch("app.config.Settings") as mock_settings:
        mock_settings.DEEPSEEK_API_KEY = "sk-test"
        mock_settings.TIANAPI_KEY = "tk-test"
        mock_settings.TIANWEATHER_API_KEY = "tw-test"
        mock_settings.EMAIL_SMTP_SERVER = "smtp.test.com"
        mock_settings.EMAIL_SENDER = "a@test.com"
        mock_settings.EMAIL_PASSWORD = "pass"
        mock_settings.EMAIL_RECEIVERS = "b@test.com"
        # 不应抛出异常
        validate_config()


def test_validate_config_missing_one_field():
    with mock.patch("app.config.Settings") as mock_settings:
        mock_settings.DEEPSEEK_API_KEY = "sk-test"
        mock_settings.TIANAPI_KEY = "tk-test"
        mock_settings.TIANWEATHER_API_KEY = "tw-test"
        mock_settings.EMAIL_SMTP_SERVER = "smtp.test.com"
        mock_settings.EMAIL_SENDER = "a@test.com"
        mock_settings.EMAIL_PASSWORD = ""  # 缺失
        mock_settings.EMAIL_RECEIVERS = "b@test.com"
        with pytest.raises(ValueError, match="EMAIL_PASSWORD"):
            validate_config()
