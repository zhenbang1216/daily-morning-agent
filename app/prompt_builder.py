from datetime import date

from app.weather_fetcher import format_weather


def format_news(news_list: list[dict[str, str]]) -> str:
    lines = []
    for idx, item in enumerate(news_list[:10], start=1):
        title = item.get("title", "")
        hotindex = item.get("hotindex", "")
        lines.append(f"{idx}. {title}（热度：{hotindex}）")
    return "\n".join(lines)


def build_prompt(news_list: list[dict[str, str]], weather: dict) -> str:
    news_text = format_news(news_list)
    weather_text = format_weather(weather)
    today = date.today().strftime("%Y年%m月%d日")

    prompt = f"""
你是一个专业的中文每日晨报助手。今天是{today}。

你的任务是根据"新闻热搜"和"天气信息"，生成一份简洁、有价值、适合早晨阅读的中文晨报。

要求：
1. 输出语言必须是中文
2. 输出 3 条最重要的晨报要点
3. 每条要点不超过 60 字
4. 要点要尽量覆盖：重大热点、社会/财经/国际趋势、与今日生活相关的信息
5. 再输出 1 条"今日行动建议"
6. 行动建议要具体、可执行，优先结合天气和热点内容
7. 输出格式必须严格如下，不要添加别的内容：

【今日晨报】
1. ...
2. ...
3. ...

【行动建议】
...

以下是输入信息：

{weather_text}

【新闻热搜】
{news_text}
""".strip()

    return prompt
