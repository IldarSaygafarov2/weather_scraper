import requests

from models.weather import WeatherData
from services.base import BaseWeatherService, WeatherServiceError


class OpenWeatherMapService(BaseWeatherService):
    """
    Провайдер погоды на базе OpenWeatherMap API.

    Требует API-ключ. Бесплатный тариф: 60 запросов/минуту.
    Документация: https://openweathermap.org/current
    """

    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self, api_key: str) -> None:
        self._api_key = api_key

    def get_weather(self, city: str) -> WeatherData:
        params = {
            "q": city,
            "appid": self._api_key,
            "units": "metric",
            "lang": "ru",
        }

        try:
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            if response.status_code == 401:
                raise WeatherServiceError("Неверный API-ключ. Проверьте файл .env") from e
            if response.status_code == 404:
                raise WeatherServiceError(f"Город '{city}' не найден") from e
            raise WeatherServiceError(f"Ошибка API: {e}") from e
        except requests.exceptions.ConnectionError as e:
            raise WeatherServiceError("Нет соединения с интернетом") from e
        except requests.exceptions.Timeout as e:
            raise WeatherServiceError("Превышено время ожидания ответа от API") from e

        return self._parse(response.json())

    @staticmethod
    def _parse(data: dict) -> WeatherData:
        return WeatherData(
            city=data["name"],
            temperature=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            humidity=data["main"]["humidity"],
            description=data["weather"][0]["description"],
            wind_speed=data["wind"]["speed"],
        )
