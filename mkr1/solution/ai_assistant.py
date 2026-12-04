
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# Знаходимо кореневу папку проєкту
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Завантажуємо API-ключ із .env
load_dotenv(PROJECT_DIR / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

# Назва моделі Gemini
MODEL_NAME = "gemini-3.5-flash-lite"


def analyze_question(question, options):
    """Аналізує тестове запитання та пояснює правильну відповідь."""

    if not API_KEY:
        raise ValueError("Не знайдено GEMINI_API_KEY у файлі .env.")

    if not question.strip():
        raise ValueError("Введи текст запитання.")

    if len(options) < 2:
        raise ValueError("Потрібно щонайменше два варіанти.")

    options_text = "\n".join(
        f"{chr(65 + i)}. {option}"
        for i, option in enumerate(options)
    )

    prompt = f"""
Ти — AI Study Assistant, помічник студента у навчанні.

Проаналізуй тестове запитання та варіанти відповідей.

ЗАПИТАННЯ:
{question}

ВАРІАНТИ ВІДПОВІДЕЙ:
{options_text}

Дотримуйся такої структури:

1. ПРАВИЛЬНА ВІДПОВІДЬ:
Вкажи літеру та повний текст варіанта.

2. ПОЯСНЕННЯ:
Простими словами поясни, чому ця відповідь правильна.

3. АНАЛІЗ ІНШИХ ВАРІАНТІВ:
Поясни, чому інші варіанти неправильні.

4. ВПЕВНЕНІСТЬ:
Вкажи орієнтовний рівень впевненості:
висока, середня або низька.

Відповідай українською мовою.
Не вигадуй фактів. Якщо запитання неоднозначне,
повідом про це прямо.
"""

    client = genai.Client(api_key=API_KEY)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini не повернув текст відповіді.")

        return response.text

    finally:
        client.close()


def check_answer(question, options, selected_index):
    """Перевіряє відповідь, яку самостійно обрав студент."""

    if not API_KEY:
        raise ValueError("Не знайдено GEMINI_API_KEY у файлі .env.")

    if not question.strip():
        raise ValueError("Введи текст запитання.")

    if len(options) < 2:
        raise ValueError("Потрібно щонайменше два варіанти.")

    if selected_index < 0 or selected_index >= len(options):
        raise ValueError("Вибери один із запропонованих варіантів.")

    options_text = "\n".join(
        f"{chr(65 + i)}. {option}"
        for i, option in enumerate(options)
    )

    selected_letter = chr(65 + selected_index)
    selected_option = options[selected_index]

    prompt = f"""
Ти — AI Study Assistant, помічник студента.

Студент самостійно відповів на тестове запитання.
Перевір його відповідь і допоможи зрозуміти матеріал.

ЗАПИТАННЯ:
{question}

ВАРІАНТИ ВІДПОВІДЕЙ:
{options_text}

ВИБІР СТУДЕНТА:
{selected_letter}. {selected_option}

Надай відповідь українською мовою за структурою:

1. РЕЗУЛЬТАТ:
Напиши, чи правильно відповів студент.

2. ПРАВИЛЬНА ВІДПОВІДЬ:
Вкажи літеру та повний текст правильного варіанта.

3. ПОЯСНЕННЯ:
Простими словами поясни правильну відповідь.

4. АНАЛІЗ ВИБОРУ:
Поясни, чому вибір студента правильний або неправильний.

5. ПОРАДА ДЛЯ НАВЧАННЯ:
Дай коротку пораду, як запам'ятати цей матеріал.

Не вигадуй фактів. Якщо запитання неоднозначне,
повідом про це прямо.
"""

    client = genai.Client(api_key=API_KEY)

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini не повернув текст відповіді.")

        return response.text

    finally:
        client.close()
