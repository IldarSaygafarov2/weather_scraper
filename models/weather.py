from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class WeatherData:
    """Модель данных о погоде."""

    city: str
    temperature: float        # °C
    feels_like: float         # °C
    humidity: int             # %
    description: str
    wind_speed: float         # м/с
    timestamp: datetime = field(default_factory=datetime.now)

    def to_dict(self) -> dict:
        return {
            "city": self.city,
            "temperature": self.temperature,
            "feels_like": self.feels_like,
            "humidity": self.humidity,
            "description": self.description,
            "wind_speed": self.wind_speed,
            "timestamp": self.timestamp.isoformat(),
        }

    def __str__(self) -> str:
        return (
            f"Погода в {self.city} [{self.timestamp:%d.%m.%Y %H:%M}]\n"
            f"  Температура : {self.temperature:+.1f}°C (ощущается {self.feels_like:+.1f}°C)\n"
            f"  Влажность   : {self.humidity}%\n"
            f"  Описание    : {self.description}\n"
            f"  Ветер       : {self.wind_speed} м/с"
        )
