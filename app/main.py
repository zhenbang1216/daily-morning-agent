from app.news_fetcher import fetch_news
from app.weather_fetcher import fetch_weather
from app.prompt_builder import build_prompt
from app.ai_summarizer import summarize_morning_report
from app.email_sender import send_email
from app.logger import setup_logger

logger = setup_logger()


def run_daily_report():
    try:
        logger.info("开始抓取新闻")
        news = fetch_news()

        logger.info("开始抓取天气")
        weather = fetch_weather()

        logger.info("开始构建 Prompt")
        prompt = build_prompt(news, weather)

        logger.info("开始调用 DeepSeek")
        report = summarize_morning_report(prompt)

        logger.info("开始发送邮件")
        send_email(report)

        logger.info("晨报发送成功")
        return report

    except Exception as e:
        logger.exception(f"晨报任务失败: {e}")
        raise