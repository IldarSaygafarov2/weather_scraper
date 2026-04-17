import os
from datetime import datetime

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from models.weather import WeatherData
from storage.base import BaseStorage


class ExcelStorage(BaseStorage):
    """Хранилище данных в формате Excel (.xlsx)."""

    _HEADERS = [
        "Город",
        "Температура (°C)",
        "Ощущается (°C)",
        "Влажность (%)",
        "Описание",
        "Ветер (м/с)",
        "Дата и время",
    ]
    _COL_WIDTHS = [18, 18, 18, 16, 24, 14, 22]

    def __init__(self, filepath: str = "data/weather.xlsx") -> None:
        self._filepath = filepath
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

    def save(self, data: WeatherData) -> None:
        wb = self._load_or_create()
        ws = wb.active

        ws.append(
            [
                data.city,
                data.temperature,
                data.feels_like,
                data.humidity,
                data.description,
                data.wind_speed,
                data.timestamp.strftime("%d.%m.%Y %H:%M"),
            ]
        )

        wb.save(self._filepath)
        print(f"  [XLS]  Сохранено в {self._filepath}")

    def load_all(self) -> list[WeatherData]:
        if not os.path.exists(self._filepath):
            return []

        wb = load_workbook(self._filepath)
        ws = wb.active
        result: list[WeatherData] = []

        for row in ws.iter_rows(min_row=2, values_only=True):
            city, temp, feels, humidity, desc, wind, ts = row
            result.append(
                WeatherData(
                    city=city,
                    temperature=temp,
                    feels_like=feels,
                    humidity=humidity,
                    description=desc,
                    wind_speed=wind,
                    timestamp=datetime.strptime(ts, "%d.%m.%Y %H:%M"),
                )
            )
        return result

    # ── приватные вспомогательные методы ────────────────────────────────

    def _load_or_create(self) -> Workbook:
        if os.path.exists(self._filepath):
            return load_workbook(self._filepath)
        return self._create_workbook()

    def _create_workbook(self) -> Workbook:
        wb = Workbook()
        ws = wb.active
        ws.title = "Погода"

        ws.append(self._HEADERS)
        self._style_header_row(ws)
        self._set_column_widths(ws)

        return wb

    @staticmethod
    def _style_header_row(ws) -> None:
        header_fill = PatternFill(
            start_color="4472C4", end_color="4472C4", fill_type="solid"
        )
        header_font = Font(color="FFFFFF", bold=True)

        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center", vertical="center")

    def _set_column_widths(self, ws) -> None:
        for i, width in enumerate(self._COL_WIDTHS, start=1):
            ws.column_dimensions[get_column_letter(i)].width = width
