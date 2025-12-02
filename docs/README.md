# Edupage Schedule AI Agent

AI-агент для получения расписания МГУ в Ташкенте через Edupage с использованием OpenAI GPT-4.

## Установка

```bash
pip install playwright openai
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
python main.py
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
from edupage_tool import get_available_groups, get_schedule_from_edupage

# Получить список групп
groups = get_available_groups()
print(groups)

# Получить расписание
schedule = get_schedule_from_edupage("2025-12-01", "Психология 1 курс")
print(schedule)
```

## Функции

### `get_available_groups() -> list[str]`
Возвращает список всех доступных учебных групп.

### `get_schedule_from_edupage(date_str: str, group_name: str = None) -> str`
Возвращает расписание на указанную дату для указанной группы.

**Параметры:**
- `date_str`: Дата в формате YYYY-MM-DD
- `group_name`: Название группы (опционально, поддерживает нечеткий поиск)

## Технические детали

- **OpenAI Model**: gpt-4-turbo-preview
- **Tool Calling**: Использует OpenAI Function Calling API
- **Fuzzy Matching**: Автоматический поиск похожих названий групп
- **Web Scraping**: Playwright для динамического контента
