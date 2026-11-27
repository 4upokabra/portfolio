# LLM Research Agent

HTTP API, который принимает тему исследования и возвращает статус. Вызовы LLM в этом демо не ходят в сеть: провайдеры описаны как заглушки.

## Стек в коде

- Python 3.11, FastAPI, Pydantic, Uvicorn
- Celery и Redis указаны в настройках
- PostgreSQL/SQLAlchemy — в зависимостях и конфиге
- `prometheus-client`
- `pytest`

Отдельного приложения Streamlit, Alembic-миграций и клиента Perplexity/Gemini в дереве нет.

## Запуск

```bash
poetry install
poetry run uvicorn app.main:app --reload
poetry run pytest
```

Ключи провайдеров читаются из окружения с префиксом `LRA_` (`LRA_OPENAI_API_KEY` и соседние). По умолчанию они пустые.

## Roadmap

Живые вызовы нескольких LLM, поиск, отчёты PDF и дашборд Grafana сюда не входят.
