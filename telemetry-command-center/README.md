# Telemetry Command Center

## Идея
Единый центр наблюдаемости, агрегирующий метрики, логи, трассировки и бизнес-метрики из разных сервисов. Позволяет строить дашборды, запускать диагностику и формировать отчёты по SLA.

## Ключевые инструменты
- FastAPI + GraphQL API
- Prometheus, Grafana, Loki, Tempo
- ClickHouse для агрегации событий
- OpenTelemetry SDK для сбора трейсов
- Redis + Celery для фоновой корреляции инцидентов
- Streamlit/Metabase для аналитических дашбордов
- Docker, docker-compose, Terraform (IaC)
- GitLab CI + pre-commit
- pytest, mypy, ruff

## Структура
- `collectors/`: интеграции с Prometheus pushgateway, Loki, внешними API
- `correlators/`: фоновые сервисы, объединяющие сигналы в инциденты
- `dashboards/`: конфигурации Grafana + Streamlit-приложение
- `api/`: FastAPI/GraphQL для запросов партнёров
- `infra/`: IaC и конфиги развёртывания
- `tests/`: проверка ETL, корреляции, API

## MVP-функциональность
- Сбор метрик/логов/трейсов из нескольких окружений
- Автоматическая группировка инцидентов и расчёт SLA
- Дашборды с drill-down до конкретных логов и трейсов
- Экспорт отчётов (PDF/CSV) по расписанию

## План развития
- ML-анализ аномалий (Prophet/Isolation Forest)
- Поддержка alert-as-code (GitOps)
- Интеграция с PagerDuty и Slack для on-call

