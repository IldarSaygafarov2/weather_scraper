"""
Weather App — учебный проект.

Демонстрирует паттерн «Стратегия» на двух уровнях:
  • Провайдер погоды  — BaseWeatherService (OpenWeatherMap, wttr.in, ...)
  • Формат хранения  — BaseStorage        (JSON, SQLite, Excel)

WeatherApp работает только с абстракциями и не зависит ни от конкретного
источника данных, ни от конкретного формата хранения.
"""

from config import try_get_api_key
from services.base import BaseWeatherService, WeatherServiceError
from services.openweathermap import OpenWeatherMapService
from services.wttr import WttrService
from storage import DatabaseStorage, ExcelStorage, JsonStorage
from storage.base import BaseStorage


class WeatherApp:
    """
    Основной класс приложения — контекст паттерна «Стратегия».

    Принимает любой провайдер (BaseWeatherService) и любое хранилище
    (BaseStorage). Оба могут быть заменены в любой момент без изменения
    кода этого класса.
    """

    def __init__(self, service: BaseWeatherService, storage: BaseStorage) -> None:
        self._service = service
        self._storage = storage

    def fetch_and_save(self, city: str) -> None:
        print(f"\nЗапрашиваю погоду для «{city}»...")
        data = self._service.get_weather(city)
        print(data)
        print()
        self._storage.save(data)

    def show_history(self) -> None:
        records = self._storage.load_all()
        if not records:
            print("  История пуста.")
            return
        for r in records:
            print(f"  • {r.city:15} {r.temperature:+.1f}°C  {r.timestamp:%d.%m.%Y %H:%M}")

    def set_service(self, service: BaseWeatherService) -> None:
        """Сменить провайдера погоды «на лету»."""
        self._service = service

    def set_storage(self, storage: BaseStorage) -> None:
        """Сменить стратегию хранения «на лету»."""
        self._storage = storage


# ── Фабричные функции ────────────────────────────────────────────────────────

def make_service(choice: str, api_key: str | None) -> BaseWeatherService:
    if choice == "1":
        if not api_key:
            raise EnvironmentError(
                "OpenWeatherMap требует API-ключ.\n"
                "Добавьте OPENWEATHER_API_KEY в файл .env"
            )
        return OpenWeatherMapService(api_key)
    if choice == "2":
        return WttrService()
    raise ValueError(f"Неизвестный провайдер: {choice!r}")


def make_storage(choice: str) -> BaseStorage:
    options: dict[str, BaseStorage] = {
        "1": JsonStorage(),
        "2": DatabaseStorage(),
        "3": ExcelStorage(),
    }
    storage = options.get(choice)
    if storage is None:
        raise ValueError(f"Неизвестный вариант: {choice!r}")
    return storage


# ── Меню ─────────────────────────────────────────────────────────────────────

MAIN_MENU = """
╔══════════════════════════════════╗
║        Weather App               ║
╠══════════════════════════════════╣
║  1. Получить погоду              ║
║  2. Показать историю             ║
║  3. Сменить провайдера погоды    ║
║  4. Сменить формат хранения      ║
║  0. Выход                        ║
╚══════════════════════════════════╝
"""

SERVICE_MENU = """
Выберите провайдера погоды:
  1 — OpenWeatherMap  (требует API-ключ)
  2 — wttr.in         (без регистрации)
"""

STORAGE_MENU = """
Выберите формат хранения:
  1 — JSON
  2 — База данных (SQLite)
  3 — Excel
"""


def select_service(api_key: str | None) -> BaseWeatherService:
    print(SERVICE_MENU)
    while True:
        choice = input("Ваш выбор: ").strip()
        try:
            return make_service(choice, api_key)
        except EnvironmentError as e:
            print(f"Ошибка: {e}")
        except ValueError:
            print("Введите 1 или 2.")


def select_storage() -> BaseStorage:
    print(STORAGE_MENU)
    while True:
        choice = input("Ваш выбор: ").strip()
        try:
            return make_storage(choice)
        except ValueError:
            print("Введите 1, 2 или 3.")


# ── Точка входа ──────────────────────────────────────────────────────────────

def main() -> None:
    api_key = try_get_api_key()

    service = select_service(api_key)
    storage = select_storage()
    app = WeatherApp(service, storage)

    while True:
        print(MAIN_MENU)
        cmd = input("Ваш выбор: ").strip()

        if cmd == "0":
            print("До свидания!")
            break

        elif cmd == "1":
            city = input("Введите название города: ").strip()
            if not city:
                print("Название города не может быть пустым.")
                continue
            try:
                app.fetch_and_save(city)
            except WeatherServiceError as e:
                print(f"Ошибка: {e}")

        elif cmd == "2":
            print("\nИстория запросов:")
            app.show_history()

        elif cmd == "3":
            service = select_service(api_key)
            app.set_service(service)
            print("Провайдер погоды изменён.")

        elif cmd == "4":
            storage = select_storage()
            app.set_storage(storage)
            print("Формат хранения изменён.")

        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    main()
