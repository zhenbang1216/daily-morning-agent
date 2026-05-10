from app.prompt_builder import format_news, build_prompt


def test_format_news_empty():
    assert format_news([]) == ""


def test_format_news_basic():
    news = [
        {"title": "新闻1", "hotindex": "100"},
        {"title": "新闻2", "hotindex": "80"},
    ]
    result = format_news(news)
    assert "新闻1" in result
    assert "热度：100" in result
    assert "新闻2" in result


def test_format_news_truncates_to_10():
    news = [{"title": f"新闻{i}", "hotindex": str(i)} for i in range(15)]
    result = format_news(news)
    lines = result.split("\n")
    assert len(lines) == 10


def test_format_news_handles_missing_keys():
    news = [{}]
    result = format_news(news)
    assert "热度：" in result


def test_build_prompt_contains_date():
    news = [{"title": "测试", "hotindex": "50"}]
    weather = {
        "date": "2026-05-10", "week": "周日", "province": "上海", "area": "浦东",
        "weather": "晴", "real": "25", "lowest": "20", "highest": "30",
        "wind": "东南风", "windsc": "3级", "humidity": "60",
        "aqi": "50", "quality": "优", "tips": "适合出行",
    }
    prompt = build_prompt(news, weather)
    assert "2026年" in prompt
    assert "【今日晨报】" in prompt
    assert "【行动建议】" in prompt
    assert "【天气速览】" in prompt
    assert "测试" in prompt
