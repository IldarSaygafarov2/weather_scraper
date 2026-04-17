import os

from dotenv import load_dotenv

load_dotenv()


def get_api_key() -> str:
    """Вернуть API-ключ из переменных окружения (нужен только для OpenWeatherMap)."""
    key = os.getenv("OPENWEATHER_API_KEY", "")
    if not key:
        raise EnvironmentError(
            "API-ключ не найден. Создайте файл .env и добавьте:\n"
            "  OPENWEATHER_API_KEY=ваш_ключ\n"
            "Получить ключ: https://home.openweathermap.org/api_keys"
        )
    return key


def try_get_api_key() -> str | None:
    """Вернуть API-ключ или None, если он не задан."""
    return os.getenv("OPENWEATHER_API_KEY") or None
