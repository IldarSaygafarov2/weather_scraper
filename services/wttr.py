import requests

from models.weather import WeatherData
from services.base import BaseWeatherService, WeatherServiceError


class WttrService(BaseWeatherService):
    """
    Провайдер погоды на базе wttr.in.

    Не требует регистрации и API-ключа.
    Документация: https://wttr.in/:help
    """

    BASE_URL = "https://wttr.in/{city}"

    def get_weather(self, city: str) -> WeatherData:
        url = self.BASE_URL.format(city=requests.utils.quote(city))
        params = {"format": "j1", "lang": "ru"}

        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                raise WeatherServiceError(f"Город '{city}' не найден") from e
            raise WeatherServiceError(f"Ошибка API: {e}") from e
        except requests.exceptions.ConnectionError as e:
            raise WeatherServiceError("Нет соединения с интернетом") from e
        except requests.exceptions.Timeout as e:
            raise WeatherServiceError("Превышено время ожидания ответа от API") from e

        return self._parse(city, response.json())

    @staticmethod
    def _parse(city: str, data: dict) -> WeatherData:
        current = data["current_condition"][0]

        # wttr.in отдаёт скорость ветра в км/ч — переводим в м/с
        wind_kmh = float(current["windspeedKmph"])
        wind_ms = round(wind_kmh / 3.6, 1)

        # Название места из ответа (может быть на английском)
        area = data["nearest_area"][0]["areaName"][0]["value"]

        return WeatherData(
            city=area or city,
            temperature=float(current["temp_C"]),
            feels_like=float(current["FeelsLikeC"]),
            humidity=int(current["humidity"]),
            description=current["weatherDesc"][0]["value"],
            wind_speed=wind_ms,
        )
