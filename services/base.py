from abc import ABC, abstractmethod

from models.weather import WeatherData


class WeatherServiceError(Exception):
    """Ошибка при получении данных о погоде."""


class BaseWeatherService(ABC):
    """
    Абстрактный класс провайдера погоды — основа паттерна «Стратегия»
    на уровне сервисов.

    Каждый конкретный класс-наследник реализует получение данных
    из своего источника (OpenWeatherMap, wttr.in, и т.д.).
    Клиентский код работает только с этим интерфейсом и не зависит
    от конкретного провайдера.
    """

    @abstractmethod
    def get_weather(self, city: str) -> WeatherData:
        """Получить текущую погоду для указанного города."""
