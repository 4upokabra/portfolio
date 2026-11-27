# Ops Insight Platform

API задач и квот на FastAPI плюс Celery-воркер приёма метрик. Авторизация и биллинг в коде не реализованы отдельными сервисами.

## Стек в коде

- Python 3.11, FastAPI, Pydantic
- Celery
- Настройки PostgreSQL, Redis и JWT
- `prometheus-client`

Нет каталогов `services/billing` и `infra/`. Terraform, Nginx и фронтенда в дереве нет.

## Запуск

```bash
cd services/api
poetry install
poetry run uvicorn app.main:app --reload
```

## Roadmap

OAuth2, панель администратора, Terraform и дашборды Grafana — не часть текущего кода.
