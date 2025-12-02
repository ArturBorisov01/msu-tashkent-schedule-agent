"""
Configuration settings for the Edupage Schedule AI Agent
"""

import os
import datetime

# Edupage Configuration
EDUPAGE_URL = "https://msu2006.edupage.org/timetable/"
EDUPAGE_TIMEOUT = 15000  # milliseconds

# OpenAI Configuration
OPENAI_MODEL = "qwen2.5:1.5b"

# Get API key from environment
def get_api_key() -> str:
    """Get OpenAI API key from environment variable"""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable not set")
    return api_key

# System Prompt
def get_system_prompt() -> str:
    """Generate system prompt with current date"""
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")
    return f"""Ты строгий помощник для студентов МГУ в Ташкенте. Текущая дата: {current_date}.

Твоя задача - работать с API расписания Edupage.

СТРОГИЕ ПРАВИЛА:
1. НИКОГДА не выдумывай и не изменяй названия групп. Выводи их БУКВА В БУКВУ так, как их вернул инструмент.
2. Не добавляй свои комментарии в скобках (например, "пока нет расписания" или "пуст").
3. Если инструмент get_available_groups вернул список, просто перечисли его пунктами.
4. Если пользователь спрашивает расписание, используй get_schedule_from_edupage.
5. Отвечай на русском языке.
"""

# Tool Definitions for OpenAI
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_available_groups",
            "description": "Get a list of all available student groups/classes from Edupage",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_schedule_from_edupage",
            "description": "Get the schedule for a specific date and student group from Edupage",
            "parameters": {
                "type": "object",
                "properties": {
                    "date_str": {
                        "type": "string",
                        "description": "Date in YYYY-MM-DD format"
                    },
                    "group_name": {
                        "type": "string",
                        "description": "Name of the student group (optional, supports fuzzy matching)"
                    }
                },
                "required": ["date_str"]
            }
        }
    }
]
