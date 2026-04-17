from abc import ABC, abstractmethod

from models.weather import WeatherData


class BaseStorage(ABC):
    """
    Абстрактный класс хранилища — основа паттерна «Стратегия».

    Каждый конкретный класс-наследник реализует свой способ
    сохранения и загрузки данных о погоде (JSON, БД, Excel).
    Клиентский код (WeatherApp) работает только с этим интерфейсом
    и не зависит от конкретного формата хранения.
    """

    @abstractmethod
    def save(self, data: WeatherData) -> None:
        """Сохранить запись о погоде."""

    @abstractmethod
    def load_all(self) -> list[WeatherData]:
        """Загрузить все сохранённые записи."""
