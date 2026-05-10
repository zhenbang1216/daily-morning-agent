import requests
from app.config import Settings
from app.retry import retry


@retry(max_attempts=3, base_delay=1)
def fetch_weather() -> dict:
    url = f"{Settings.TIANWEATHER_BASE_URL}/tianqi/index"

    params = {
        "key": Settings.TIANWEATHER_API_KEY,
        "city": Settings.CITY,
        "type": Settings.TYPE,
    }

    response = requests.get(url, params=params, timeout=20)
    response.raise_for_status()

    data = response.json()

    code = data.get("code")
    msg = data.get("msg", "")
    if code != 200:
        raise Exception(f"天气接口返回异常，code={code}, msg={msg}, data={data}")

    result = data.get("result", {})

    weather_info = {
        "date": result.get("date", ""),
        "week": result.get("week", ""),
        "province": result.get("province", ""),
        "area": result.get("area", ""),
        "weather": result.get("weather", ""),
        "real": result.get("real", ""),
        "lowest": result.get("lowest", ""),
        "highest": result.get("highest", ""),
        "wind": result.get("wind", ""),
        "windsc": result.get("windsc", ""),
        "humidity": result.get("humidity", ""),
        "aqi": result.get("aqi", ""),
        "quality": result.get("quality", ""),
        "tips": result.get("tips", ""),
    }

    return weather_info


def format_weather(weather: dict) -> str:
    return f"""
【天气速览】
📅 日期：{weather.get('date', '')} {weather.get('week', '')}
📍 地区：{weather.get('province', '')}{weather.get('area', '')}
🌤 天气：{weather.get('weather', '')}
🌡 当前温度：{weather.get('real', '')}
📉 最低温：{weather.get('lowest', '')}
📈 最高温：{weather.get('highest', '')}
🍃 风况：{weather.get('wind', '')} {weather.get('windsc', '')}
💧 湿度：{weather.get('humidity', '')}%
🌿 空气质量：{weather.get('quality', '')}（AQI {weather.get('aqi', '')}）

【出行建议】
{weather.get('tips', '')}
""".strip()
