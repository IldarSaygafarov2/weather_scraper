import os
import sqlite3
from datetime import datetime

from models.weather import WeatherData
from storage.base import BaseStorage


class DatabaseStorage(BaseStorage):
    """Хранилище данных в SQLite-базе данных."""

    _CREATE_TABLE = """
        CREATE TABLE IF NOT EXISTS weather (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            city        TEXT    NOT NULL,
            temperature REAL    NOT NULL,
            feels_like  REAL    NOT NULL,
            humidity    INTEGER NOT NULL,
            description TEXT    NOT NULL,
            wind_speed  REAL    NOT NULL,
            timestamp   TEXT    NOT NULL
        )
    """

    def __init__(self, db_path: str = "data/weather.db") -> None:
        self._db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self._init_db()

    def save(self, data: WeatherData) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO weather
                    (city, temperature, feels_like, humidity, description, wind_speed, timestamp)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    data.city,
                    data.temperature,
                    data.feels_like,
                    data.humidity,
                    data.description,
                    data.wind_speed,
                    data.timestamp.isoformat(),
                ),
            )
        print(f"  [DB]   Сохранено в {self._db_path}")

    def load_all(self) -> list[WeatherData]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT city, temperature, feels_like, humidity, description, wind_speed, timestamp "
                "FROM weather ORDER BY id"
            ).fetchall()
        return [self._from_row(row) for row in rows]

    # ── приватные вспомогательные методы ────────────────────────────────

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.execute(self._CREATE_TABLE)

    @staticmethod
    def _from_row(row: sqlite3.Row) -> WeatherData:
        return WeatherData(
            city=row["city"],
            temperature=row["temperature"],
            feels_like=row["feels_like"],
            humidity=row["humidity"],
            description=row["description"],
            wind_speed=row["wind_speed"],
            timestamp=datetime.fromisoformat(row["timestamp"]),
        )
