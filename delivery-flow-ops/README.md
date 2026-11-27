# Delivery Flow Ops

API релизов на FastAPI и Celery-воркер шагов пайплайна. Уведомление в Slack — функция-заглушка.

## Стек в коде

- Python 3.11, FastAPI, Pydantic, Uvicorn
- Celery
- Настройки PostgreSQL и Redis
- `prometheus-client`
- `pytest` в зависимостях API

Каталогов `terraform/`, `ci/`, `services/orchestrator`, `services/quality` и `services/feedback` нет. gRPC в коде нет.

## Запуск

```bash
cd services/api
poetry install
poetry run uvicorn app.main:app --reload
```

Воркер лежит в `services/tasks` и ожидает брокер Celery из настроек.

## Roadmap

Terraform, Ansible, gRPC, Docker, GitHub Actions и дашборды Grafana в репозиторий не входят.
