import os

from openai import OpenAI

API_BASE_URL = "https://foundation-models.api.cloud.ru/v1"
MODEL = "GigaChat/GigaChat-4-708B-A41"


def call_llm(system_prompt: str, user_text: str) -> str:
    api_key = os.environ.get("API_KEY")
    if not api_key:
        raise RuntimeError("Не задан API_KEY (см. .env.example)")
    client = OpenAI(api_key=api_key, base_url=API_BASE_URL)
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=2500,
        temperature=0.5,
        presence_penalty=0,
        top_p=0.95,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text},
        ],
    )
    return response.choices[0].message.content or ""


CRITIC_PROMPT = """Ты — эксперт по академическим публикациям в области региональной экономики и машинного обучения.
Оцени каждую работу по критериям: наличие ML-методов, работа с региональными данными, валидация результатов, воспроизводимость.
Присвой рейтинг: высокий/средний/низкий.
Для каждой работы дай краткий комментарий (1–2 предложения), почему она полезна или ограничена для обзора литературы.
Ответ верни в виде списка: для каждой статьи — название, рейтинг, комментарий."""


def critic_agent(article_text: str) -> str:
    return call_llm(CRITIC_PROMPT, article_text)


STRUCTURER_PROMPT = """Извлеки из текста статьи следующие поля:
- цель исследования
- используемые данные (источники, регионы, период)
- методы машинного обучения
- метрики качества
- основные выводы
- ограничения и возможные направления развития

Представь результат в виде JSON-объекта.
Если информация отсутствует — поставь null.
Не придумывай данные, которых нет в тексте."""


def structurer_agent(article_text: str) -> str:
    return call_llm(STRUCTURER_PROMPT, article_text)


SYNTHESIZER_PROMPT = """На основе структурированных данных по статьям подготовь краткий аналитический отчёт (не более 300 слов):
- какие ML-методы чаще всего применяются
- какие наборы данных используются
- какие метрики считаются стандартными
- какие проблемы и пробелы остаются

Затем предложи 3–5 тем для студенческих исследований с формулировками задач и возможными методами.
Опирайся ТОЛЬКО на предоставленные данные. Если данных недостаточно для вывода — укажи это."""


def synthesizer_agent(structured_data: str) -> str:
    return call_llm(SYNTHESIZER_PROMPT, structured_data)


def searcher_agent(articles: list[str]) -> list[str]:
    return articles
