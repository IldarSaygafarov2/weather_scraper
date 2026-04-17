# Weather App — учебный проект

Консольное приложение для получения данных о текущей погоде
и сохранения их в нескольких форматах: **JSON**, **SQLite** и **Excel**.

---

## Темы, которые разбираются на примере проекта

| Тема | Где смотреть |
|---|---|
| Паттерн **Strategy** | `storage/base.py`, `storage/*.py`, `main.py → WeatherApp` |
| Абстрактные классы (ABC) | `storage/base.py` |
| Dataclass-модели | `models/weather.py` |
| REST API + обработка ошибок | `services/weather_service.py` |
| Работа с JSON | `storage/json_storage.py` |
| Работа с SQLite | `storage/db_storage.py` |
| Работа с Excel (openpyxl) | `storage/excel_storage.py` |
| Переменные окружения (.env) | `config.py`, `.env.example` |
| Виртуальное окружение (venv) | раздел «Быстрый старт» |

---

## Архитектура

```
weather_app/
├── models/
│   └── weather.py          # WeatherData — dataclass-модель
├── services/
│   └── weather_service.py  # WeatherService — обращение к API
├── storage/
│   ├── base.py             # BaseStorage — абстрактный класс (Strategy)
│   ├── json_storage.py     # JsonStorage
│   ├── db_storage.py       # DatabaseStorage (SQLite)
│   └── excel_storage.py    # ExcelStorage
├── data/                   # создаётся автоматически (в .gitignore)
├── config.py               # чтение API-ключа из .env
├── main.py                 # точка входа + CLI
├── .env.example            # шаблон файла с секретами
├── requirements.txt
└── .gitignore
```

### Паттерн «Стратегия»

```
WeatherApp (контекст)
    │  использует
    ▼
BaseStorage (абстрактный интерфейс)
    ├── JsonStorage
    ├── DatabaseStorage
    └── ExcelStorage
```

`WeatherApp` работает только с `BaseStorage`. Конкретная реализация
подставляется снаружи и может быть заменена в любой момент — `WeatherApp`
об этом ничего не знает.

---

## Быстрый старт

### 1. Получить API-ключ

Зарегистрируйтесь на [openweathermap.org](https://openweathermap.org/)
и скопируйте ключ из раздела «API keys».

### 2. Создать виртуальное окружение и установить зависимости

```bash
python -m venv venv
source venv/bin/activate      # macOS / Linux
# venv\Scripts\activate       # Windows

pip install -r requirements.txt
```

### 3. Настроить файл `.env`

```bash
cp .env.example .env
# Откройте .env и вставьте ваш ключ:
# OPENWEATHER_API_KEY=ваш_ключ
```

### 4. Запустить приложение

```bash
python main.py
```

---

## Зависимости

| Пакет | Для чего |
|---|---|
| `requests` | HTTP-запросы к API погоды |
| `python-dotenv` | загрузка `.env`-файла |
| `openpyxl` | чтение и запись Excel-файлов |

`sqlite3` — встроенный модуль Python, отдельная установка не нужна.
