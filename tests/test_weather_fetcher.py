from app.weather_fetcher import format_weather


def test_format_weather_complete():
    weather = {
        "date": "2026-05-10",
        "week": "周日",
        "province": "上海",
        "area": "浦东",
        "weather": "晴",
        "real": "25℃",
        "lowest": "20℃",
        "highest": "30℃",
        "wind": "东南风",
        "windsc": "3级",
        "humidity": "60",
        "aqi": "50",
        "quality": "优",
        "tips": "适合出行",
    }
    result = format_weather(weather)
    assert "2026-05-10" in result
    assert "上海浦东" in result
    assert "晴" in result
    assert "25℃" in result
    assert "优" in result
    assert "适合出行" in result


def test_format_weather_missing_keys():
    weather = {}
    result = format_weather(weather)
    # 不应该抛出异常
    assert "【天气速览】" in result
