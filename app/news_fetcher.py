import requests
from app.config import Settings
from app.retry import retry


@retry(max_attempts=3, base_delay=1)
def fetch_news() -> list[dict[str, str]]:
    url = f"{Settings.TIANAPI_BASE_URL}/{Settings.TIANAPI_NEWS_TYPE}/index"
    params = {
        "key": Settings.TIANAPI_KEY,
        "num": Settings.TIANAPI_NEWS_NUM,
    }

    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()

    data = response.json()

    code = data.get("code")
    msg = data.get("msg", "")
    if code != 200:
        raise Exception(f"天行接口返回异常，code={code}, msg={msg}, data={data}")

    result = data.get("result", {})
    hot_list = result.get("list", [])

    formatted_news = []
    for item in hot_list:
        formatted_news.append({
            "title": item.get("word", ""),
            "hotindex": item.get("hotindex", ""),
        })

    return formatted_news
