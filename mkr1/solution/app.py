
import json
import time
from datetime import datetime
from pathlib import Path

import streamlit as st

from ai_assistant import analyze_question, check_answer


PROJECT_DIR = Path(__file__).resolve().parent.parent
HISTORY_FILE = PROJECT_DIR / "data" / "history.json"


def load_history():
    if not HISTORY_FILE.exists():
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_history(question, options, answer, elapsed_time):
    history = load_history()

    record = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "question": question,
        "options": options,
        "answer": answer,
        "time_seconds": round(elapsed_time, 2)
    }

    history.append(record)

    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=4)


# Налаштування сторінки
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI Study Assistant")
st.subheader("Персональний помічник для навчання")

st.write(
    "Введи тестове запитання та варіанти відповідей. "
    "Штучний інтелект Gemini допоможе розібратися з матеріалом."
)

st.divider()

# Вибір режиму роботи
mode = st.radio(
    "Вибери режим роботи:",
    [
        "Знайти правильну відповідь",
        "Перевірити себе"
    ],
    horizontal=True
)

# Форма введення запитання
with st.form("question_form"):
    st.subheader("Тестове запитання")

    question = st.text_area(
        "Введи текст запитання:",
        placeholder="Наприклад: Що таке штучний інтелект?",
        height=110
    )

    st.write("Варіанти відповідей:")

    option_a = st.text_input("A", placeholder="Перший варіант")
    option_b = st.text_input("B", placeholder="Другий варіант")
    option_c = st.text_input("C", placeholder="Третій варіант")
    option_d = st.text_input("D", placeholder="Четвертий варіант")

    submitted = st.form_submit_button(
        "Продовжити",
        use_container_width=True
    )


# Обробка введеного запитання
if submitted:
    options = [
        option.strip()
        for option in [option_a, option_b, option_c, option_d]
        if option.strip()
    ]

    if not question.strip():
        st.warning("Спочатку введи текст запитання.")

    elif len(options) < 2:
        st.warning("Введи щонайменше два варіанти відповідей.")

    else:
        st.session_state["current_question"] = question.strip()
        st.session_state["current_options"] = options

        st.session_state.pop("last_result", None)
        st.session_state.pop("last_time", None)


# Режим самостійної перевірки
if (
    mode == "Перевірити себе"
    and "current_question" in st.session_state
):
    st.divider()
    st.subheader("📝 Обери свою відповідь")

    current_options = st.session_state["current_options"]

    selected_option = st.radio(
        "Який варіант ти вважаєш правильним?",
        options=range(len(current_options)),
        format_func=lambda i: (
            f"{chr(65 + i)}. {current_options[i]}"
        ),
        key="selected_answer"
    )

    if st.button("Перевірити мою відповідь", use_container_width=True):
        try:
            with st.spinner("Gemini перевіряє твою відповідь..."):
                start_time = time.perf_counter()

                result = check_answer(
                    st.session_state["current_question"],
                    current_options,
                    selected_option
                )

                elapsed_time = time.perf_counter() - start_time

                save_history(
                    st.session_state["current_question"],
                    current_options,
                    result,
                    elapsed_time
                )

            st.session_state["last_result"] = result
            st.session_state["last_time"] = round(elapsed_time, 2)

            st.success("Перевірку завершено!")

        except Exception as error:
            st.error(f"Не вдалося перевірити відповідь: {error}")


# Звичайний режим аналізу
if (
    mode == "Знайти правильну відповідь"
    and "current_question" in st.session_state
):
    if st.button("🔍 Проаналізувати запитання", use_container_width=True):
        try:
            with st.spinner("Gemini аналізує запитання..."):
                start_time = time.perf_counter()

                result = analyze_question(
                    st.session_state["current_question"],
                    st.session_state["current_options"]
                )

                elapsed_time = time.perf_counter() - start_time

                save_history(
                    st.session_state["current_question"],
                    st.session_state["current_options"],
                    result,
                    elapsed_time
                )

            st.session_state["last_result"] = result
            st.session_state["last_time"] = round(elapsed_time, 2)

            st.success("Аналіз успішно завершено!")

        except Exception as error:
            st.error(f"Не вдалося отримати відповідь: {error}")


# Відображення результату
if "last_result" in st.session_state:
    st.divider()
    st.subheader("📘 Результат")

    st.markdown(st.session_state["last_result"])

    st.caption(
        f"Час отримання відповіді: "
        f"{st.session_state['last_time']} сек."
    )


# Статистика використання
st.divider()
st.subheader("📊 Статистика використання")

history = load_history()

if history:
    total_questions = len(history)

    total_time = sum(
        item.get("time_seconds", 0)
        for item in history
    )

    average_time = total_time / total_questions

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Оброблено запитань",
            total_questions
        )

    with col2:
        st.metric(
            "Середній час відповіді",
            f"{average_time:.2f} сек."
        )

    with col3:
        st.metric(
            "Загальний час роботи AI",
            f"{total_time:.2f} сек."
        )

# Історія запитань
st.divider()
st.subheader("📚 Історія запитань")

if history:
    st.write(
        f"Усього оброблено запитань: **{len(history)}**"
    )

    for index, item in enumerate(reversed(history), start=1):
        with st.expander(
            f"Запитання №{len(history) - index + 1}: "
            f"{item['question'][:70]}"
        ):
            st.write("**Запитання:**")
            st.write(item["question"])

            st.write("**Варіанти відповідей:**")

            for option_index, option in enumerate(item["options"]):
                st.write(f"{chr(65 + option_index)}. {option}")

            st.write("**Відповідь Gemini:**")
            st.markdown(item["answer"])

            st.caption(
                f"Дата: {item['date']} | "
                f"Час аналізу: {item['time_seconds']} сек."
            )

else:
    st.info("Історія поки порожня. Додай перше запитання.")


st.divider()

st.caption(
    "AI Study Assistant | Навчальний проєкт | Python + Gemini API"
)
