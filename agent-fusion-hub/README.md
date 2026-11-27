# Agent Fusion Hub

HTTP API на FastAPI: регистрация агентов и запуск пошаговых сценариев. Состояние в этом демо хранится в памяти процесса. Внешние LLM не вызываются, пока не задан ключ в окружении.

## Стек в коде

- Python 3.11, FastAPI, Pydantic, Uvicorn
- `prometheus-client` — эндпоинт метрик
- `httpx`, `redis` и `opentelemetry-sdk` указаны в зависимостях
- `pytest`

Пакет `aiokafka` есть в `pyproject.toml`, в коде им никто не пользуется.

## Запуск

```bash
poetry install
poetry run uvicorn app.main:app --reload
poetry run pytest
```

## Roadmap

Kafka как шина между агентами, vector store, фронтенд, Docker/GitHub Actions, Grafana и Sentry в репозитории не собраны.
