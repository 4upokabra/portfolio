# Ops Insight Platform

## Идея
Высоконагруженная backend-платформа для операционной команды: управление задачами, квотами, аналитикой и SLA, рассчитанная на масштаб и отказоустойчивость.

## Ключевые инструменты
- FastAPI + Uvicorn
- PostgreSQL + SQLAlchemy + Alembic
- Redis + Celery для очередей и фоновых задач
- Traefik/Nginx как reverse proxy
- Docker, docker-compose, Terraform (при необходимости) для инфраструктуры
- GitHub Actions/GitLab CI для CI/CD
- Prometheus, Grafana, Loki, Sentry для наблюдаемости
- pytest, mypy, ruff, coverage, pre-commit

## Архитектура директорий
- `services/api`: FastAPI-приложение с авторизацией (OAuth2/JWT), квотированием и идемпотентностью
- `services/tasks`: Celery workers, обработка тяжёлых задач
- `services/billing`: сервис квот и биллинга
- `infra/`: конфигурации Docker, Traefik, CI/CD
- `tests/`: e2e и нагрузочные сценарии

## MVP-функциональность
- Авторизация, роли и квоты на операции
- API для запуска задач, очередь с повторными попытками и идемпотентностью
- Мониторинг SLA, алёрты по превышению p95, трассировки
- Панель администрирования (FastAPI Admin / фронт на Next.js)

## План развития
- Горизонтальное масштабирование (Kubernetes)
- Интеграция с LLM-агентами для поддержки операторов
- Авто генерация отчётов (PDF/BI) с использованием шаблонов

