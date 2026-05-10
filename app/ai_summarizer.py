from openai import OpenAI
from app.config import Settings
from app.retry import retry


client = OpenAI(
    api_key=Settings.DEEPSEEK_API_KEY,
    base_url=Settings.DEEPSEEK_BASE_URL,
    timeout=60.0,
)


@retry(max_attempts=3, base_delay=2)
def summarize_morning_report(prompt: str) -> str:
    response = client.chat.completions.create(
        model=Settings.DEEPSEEK_MODEL,
        messages=[
            {
                "role": "system",
                "content": "你是一个简洁、准确、实用的中文日报助手。",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content
