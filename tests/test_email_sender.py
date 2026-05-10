import os
from unittest import mock

from app.email_sender import get_receivers, build_email_message


class TestGetReceivers:
    def test_single_receiver(self, monkeypatch):
        monkeypatch.setenv("EMAIL_RECEIVERS", "a@qq.com")
        # 由于 config 在 import 时已加载，这里直接测试解析逻辑
        with mock.patch("app.email_sender.Settings") as mock_settings:
            mock_settings.EMAIL_RECEIVERS = "a@qq.com"
            result = get_receivers()
            assert result == ["a@qq.com"]

    def test_multiple_receivers(self, monkeypatch):
        with mock.patch("app.email_sender.Settings") as mock_settings:
            mock_settings.EMAIL_RECEIVERS = "a@qq.com, b@qq.com, c@qq.com"
            result = get_receivers()
            assert result == ["a@qq.com", "b@qq.com", "c@qq.com"]

    def test_empty_receivers(self):
        with mock.patch("app.email_sender.Settings") as mock_settings:
            mock_settings.EMAIL_RECEIVERS = ""
            result = get_receivers()
            assert result == []

    def test_receivers_with_spaces(self):
        with mock.patch("app.email_sender.Settings") as mock_settings:
            mock_settings.EMAIL_RECEIVERS = " a@qq.com , b@qq.com "
            result = get_receivers()
            assert result == ["a@qq.com", "b@qq.com"]


def test_build_email_message():
    with mock.patch("app.email_sender.Settings") as mock_settings:
        mock_settings.EMAIL_SENDER = "sender@qq.com"
        msg = build_email_message("receiver@qq.com", "测试报告")
        assert msg["Subject"] == "每日 AI 晨报"
        assert msg["From"] == "sender@qq.com"
        assert msg["To"] == "receiver@qq.com"
