import pytest
from app.retry import retry


def test_retry_success_on_first_attempt():
    call_count = 0

    @retry(max_attempts=3, base_delay=0)
    def succeed():
        nonlocal call_count
        call_count += 1
        return "ok"

    result = succeed()
    assert result == "ok"
    assert call_count == 1


def test_retry_success_after_failures():
    call_count = 0

    @retry(max_attempts=3, base_delay=0)
    def succeed_on_third():
        nonlocal call_count
        call_count += 1
        if call_count < 3:
            raise ValueError("临时错误")
        return "ok"

    result = succeed_on_third()
    assert result == "ok"
    assert call_count == 3


def test_retry_exhausted():
    call_count = 0

    @retry(max_attempts=3, base_delay=0)
    def always_fail():
        nonlocal call_count
        call_count += 1
        raise ValueError("永久错误")

    with pytest.raises(ValueError):
        always_fail()
    assert call_count == 3
