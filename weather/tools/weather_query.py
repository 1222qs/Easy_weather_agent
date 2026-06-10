from typing import Any
import httpx
from langchain_core.tools import tool


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


def _get_location(city: str) -> dict[str, Any]:
    params = {
        "name": city,
        "count": 1,
        "language": "zh",
        "format": "json",
    }

    with httpx.Client(timeout=10.0) as client:
        response = client.get(GEOCODING_URL, params=params)
        response.raise_for_status()
        data = response.json()

    results = data.get("results") or []
    if not results:
        raise ValueError(f"没有找到城市：{city}")

    return results[0]


@tool
def get_weather(city: str, days: int = 1) -> str:
    """
    查询指定城市的实时天气和未来几天天气预报。
    city: 城市名，例如 北京、上海、Tokyo、New York。
    days: 预报天数，1 到 7。
    """
    days = max(1, min(days, 7))
    location = _get_location(city)

    latitude = location["latitude"]
    longitude = location["longitude"]
    display_name = ", ".join(
        str(x)
        for x in [
            location.get("name"),
            location.get("admin1"),
            location.get("country"),
        ]
        if x
    )

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "precipitation",
            "weather_code",
            "wind_speed_10m",
        ],
        "daily": [
            "weather_code",
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_probability_max",
        ],
        "forecast_days": days,
        "timezone": "auto",
    }

    with httpx.Client(timeout=10.0) as client:
        response = client.get(FORECAST_URL, params=params)
        response.raise_for_status()
        data = response.json()

    current = data.get("current", {})
    daily = data.get("daily", {})

    return (
        f"地点：{display_name}\n"
        f"当前温度：{current.get('temperature_2m')}℃\n"
        f"体感温度：{current.get('apparent_temperature')}℃\n"
        f"相对湿度：{current.get('relative_humidity_2m')}%\n"
        f"降水量：{current.get('precipitation')} mm\n"
        f"风速：{current.get('wind_speed_10m')} km/h\n"
        f"天气：{current.get('weather_code')}\n"
        f"未来最高温：{daily.get('temperature_2m_max')}\n"
        f"未来最低温：{daily.get('temperature_2m_min')}\n"
        f"最大降水概率：{daily.get('precipitation_probability_max')}\n"
    )