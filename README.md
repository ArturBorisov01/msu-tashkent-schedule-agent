# Edupage Schedule AI Agent

AI-агент для получения расписания МГУ в Ташкенте через Edupage с использованием OpenAI GPT-5.

## Структура проекта

```
2. Tool-calling/
├── src/                    # Исходный код приложения
│   ├── __init__.py
│   ├── main.py            # Главный AI-агент
│   ├── edupage_tool.py    # Функции для работы с Edupage
│   └── config.py          # Конфигурация и настройки
├── tests/                 # Тестовые файлы
│   ├── __init__.py
│   ├── test_edupage_api.py
│   ├── test_get_classes.py
│   └── test_playwright.py
├── scripts/               # Вспомогательные скрипты
│   ├── inspect_edupage.py
│   ├── inspect_groups.py
│   └── check_help.py
├── temp/                  # Временные файлы (HTML дампы, скриншоты)
├── docs/                  # Документация
├── .gitignore
├── requirements.txt
└── README.md
```

## Установка

1. Клонируйте репозиторий
2. Установите зависимости:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## Настройка

Установите переменную окружения с вашим OpenAI API ключом:

```bash
# Windows (PowerShell)
$env:OPENAI_API_KEY="your-api-key-here"

# Linux/Mac
export OPENAI_API_KEY="your-api-key-here"
```

## Использование

### Запуск AI-агента

```bash
# Из корневой директории проекта
python -m src.main
```

### Примеры запросов

```
Вы: Привет!
🤖 Ассистент: Здравствуйте! Чем могу помочь?

Вы: Какие группы доступны?
🔧 Вызываю get_available_groups...
🤖 Ассистент: [список групп]

Вы: Покажи расписание на сегодня для Психология 1 курс
🔧 Вызываю get_schedule_from_edupage...
🤖 Ассистент: [расписание]
```

### Прямое использование функций

```python
from src.edupage_tool import get_available_groups, get_schedule_from_edupage

# Получить список групп
groups = get_available_groups()
print(groups)

# Получить расписание
schedule = get_schedule_from_edupage("2025-12-01", "Психология 1 курс")
print(schedule)
```

## API Функции

### `get_available_groups() -> list[str]`
Возвращает список всех доступных учебных групп.

### `get_schedule_from_edupage(date_str: str, group_name: str = None) -> str`
Возвращает расписание на указанную дату для указанной группы.

**Параметры:**
- `date_str`: Дата в формате YYYY-MM-DD
- `group_name`: Название группы (опционально, поддерживает нечеткий поиск)

### `get_unique_subjects(date_str: str, group_name: str = None) -> list[str]`
Возвращает список уникальных предметов из расписания.

## Конфигурация

Все настройки находятся в `src/config.py`:
- `EDUPAGE_URL` - URL Edupage
- `EDUPAGE_TIMEOUT` - Таймаут для загрузки страниц
- `OPENAI_MODEL` - Модель OpenAI для использования
- `TOOLS` - Определения инструментов для OpenAI

## Технические детали

- **OpenAI Model**: gpt-5
- **Tool Calling**: Использует OpenAI Function Calling API
- **Fuzzy Matching**: Автоматический поиск похожих названий групп
- **Web Scraping**: Playwright для динамического контента

## Разработка

### Запуск тестов

```bash
# Запуск всех тестов
python -m pytest tests/

# Запуск конкретного теста
python -m pytest tests/test_edupage_api.py
```

### Отладочные скрипты

```bash
# Проверка доступных групп
python scripts/inspect_groups.py

# Инспекция страницы Edupage
python scripts/inspect_edupage.py
```

## Лицензия

MIT License
