import time

from app.config import validate_config
from app.news_fetcher import fetch_news
from app.weather_fetcher import fetch_weather
from app.prompt_builder import build_prompt
from app.ai_summarizer import summarize_morning_report
from app.email_sender import send_email
from app.logger import setup_logger

logger = setup_logger()


def run_daily_report() -> str:
    validate_config()

    try:
        t0 = time.perf_counter()
        logger.info("开始抓取新闻")
        news = fetch_news()
        logger.info("新闻抓取完成，共 %d 条，耗时 %.1fs", len(news), time.perf_counter() - t0)

        t0 = time.perf_counter()
        logger.info("开始抓取天气")
        weather = fetch_weather()
        logger.info("天气抓取完成，耗时 %.1fs", time.perf_counter() - t0)

        t0 = time.perf_counter()
        logger.info("开始构建 Prompt")
        prompt = build_prompt(news, weather)
        logger.info("Prompt 构建完成，耗时 %.1fs", time.perf_counter() - t0)

        t0 = time.perf_counter()
        logger.info("开始调用 DeepSeek")
        report = summarize_morning_report(prompt)
        logger.info("AI 总结完成，耗时 %.1fs", time.perf_counter() - t0)

        t0 = time.perf_counter()
        logger.info("开始发送邮件")
        send_email(report)
        logger.info("邮件发送完成，耗时 %.1fs", time.perf_counter() - t0)

        logger.info("晨报任务全部完成")
        return report

    except Exception as e:
        logger.exception("晨报任务失败: %s", e)
        raise
