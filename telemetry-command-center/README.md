# Telemetry Command Center

API инцидентов на FastAPI. Коллекторы Prometheus и Loki возвращают заранее заданные словари, а не данные живого кластера. Коррелятор группирует эти заглушки.

## Стек в коде

- Python 3.11, FastAPI, Pydantic, Uvicorn
- `prometheus-client` в API
- Redis указан в настройках

Нет GraphQL, ClickHouse, Celery, Grafana, Tempo, Streamlit и Terraform. Каталогов `dashboards/` и `infra/` нет.

## Запуск

```bash
cd api
poetry install
poetry run uvicorn app.main:app --reload
```

## Roadmap

Настоящий сбор метрик и логов, ClickHouse, Grafana и IaC в этот репозиторий не входят.
