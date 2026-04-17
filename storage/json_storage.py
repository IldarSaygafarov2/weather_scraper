import json
import os
from datetime import datetime

from models.weather import WeatherData
from storage.base import BaseStorage


class JsonStorage(BaseStorage):
    """Хранилище данных в формате JSON."""

    def __init__(self, filepath: str = "data/weather.json") -> None:
        self._filepath = filepath
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

    def save(self, data: WeatherData) -> None:
        records = self._read_raw()
        records.append(data.to_dict())

        with open(self._filepath, "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)

        print(f"  [JSON] Сохранено в {self._filepath}")

    def load_all(self) -> list[WeatherData]:
        return [self._from_dict(r) for r in self._read_raw()]

    # ── приватные вспомогательные методы ────────────────────────────────

    def _read_raw(self) -> list[dict]:
        if not os.path.exists(self._filepath):
            return []
        with open(self._filepath, encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def _from_dict(d: dict) -> WeatherData:
        return WeatherData(
            city=d["city"],
            temperature=d["temperature"],
            feels_like=d["feels_like"],
            humidity=d["humidity"],
            description=d["description"],
            wind_speed=d["wind_speed"],
            timestamp=datetime.fromisoformat(d["timestamp"]),
        )
