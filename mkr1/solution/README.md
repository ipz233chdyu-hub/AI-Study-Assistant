# 🎓 AI Study Assistant

**AI Study Assistant** — це навчальний вебзастосунок на Python, який використовує штучний інтелект Google Gemini для аналізу тестових запитань і допомоги студентам у навчанні.

## Можливості

- 🔍 **Пошук правильної відповіді** — AI аналізує запитання та варіанти відповідей.
- 📝 **Перевірка себе** — користувач сам обирає відповідь, після чого AI перевіряє її.
- 💡 **Пояснення** — програма пояснює правильну відповідь та аналізує інші варіанти.
- 📚 **Історія запитань** — зберігає попередні запити та результати.
- 📊 **Статистика** — показує кількість запитань і час отримання відповідей.

## Використані технології

- Python
- Streamlit
- Google Gemini API
- google-genai
- python-dotenv
- JSON

## Структура проєкту

```text
AI Study Assistant/
├── mkr1/
│   ├── requirements.txt
│   ├── report.md
│   ├── data/
│   │   └── .gitkeep
│   ├── evidence/
│   └── solution/
│       ├── app.py
│       ├── ai_assistant.py
│       └── README.md
├── .env
└── .gitignore
```

# Встановлення та запуск

## 1. Клонування проєкту

```powershell
git clone YOUR_REPOSITORY_URL
```

## 2. Перехід до папки проєкту

```powershell
cd "AI Study Assistant/mkr1"
```

## 3. Створення віртуального середовища

```powershell
python -m venv .venv
```

## 4. Активація середовища

```powershell
.\.venv\Scripts\Activate.ps1
```

## 5. Встановлення залежностей

```powershell
pip install -r requirements.txt
```

## 6. Налаштування API-ключа

У кореневій папці проєкту створи файл .env і додай:
```text
GEMINI_API_KEY=твій_api_ключ
```

Замість `твій_api_ключ` потрібно вставити власний ключ Google Gemini API.

## 7. Запуск застосунку

```powershell
python -m streamlit run solution/app.py
```

Після запуску відкрий адресу, яку покаже Streamlit, зазвичай:

```text
http://localhost:8501
```

## Безпека

API-ключ зберігається у файлі `.env`. Цей файл доданий до `.gitignore`, тому його не потрібно публікувати у відкритому GitHub-репозиторії.