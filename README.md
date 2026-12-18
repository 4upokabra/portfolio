# Portfolio Projects

Демонстрационные backend-сервисы на Python. Это каркасы: FastAPI, настройки через окружение и заглушки внешних API. Они показывают структуру кода, а не боевой деплой.

## Новые проекты

Полноценные проекты со схемой, запуском через `docker compose up`, тестами, CI и цифрами из настоящих прогонов:

- [event-ingest](https://github.com/4upokabra/event-ingest): приём событий на FastAPI через Redis Streams в ClickHouse, нагрузочные тесты k6, отказоустойчивость.
- [llm-gateway](https://github.com/4upokabra/llm-gateway): шлюз к LLM с роутингом, fallback, circuit breaker, кэшем и RAG на pgvector.
- [insights-web](https://github.com/4upokabra/insights-web): фронтенд на Next.js 15 и TypeScript к двум сервисам выше.
- [legacy-to-fastapi](https://github.com/4upokabra/legacy-to-fastapi): перенос модуля с Perl на FastAPI (strangler fig, golden master, shadow traffic).
- [go-notify](https://github.com/4upokabra/go-notify): сервис уведомлений на Go: Kafka, gRPC, Helm, деплой в kind.
- [data-platform-lite](https://github.com/4upokabra/data-platform-lite): ETL на Airflow и ClickHouse с проверками качества.
- [price-crawler](https://github.com/4upokabra/price-crawler): краулер цен на Scrapy и Playwright.

Сервисы ниже — более ранние учебные каркасы.

## Проекты

- `agent-fusion-hub/` — HTTP API для регистрации агентов и запуска сценариев.
- `chat-sentinel/` — API инцидентов из чатов и заготовки ботов Telegram/Slack.
- `delivery-flow-ops/` — API релизов и Celery-воркер пайплайна.
- `llm-research-agent/` — API постановки исследования и заглушки LLM-провайдеров.
- `ops-insight-platform/` — API задач и квот, Celery-воркер.
- `telemetry-command-center/` — API инцидентов и коллекторы-заглушки метрик и логов.

## Что есть в коде

- Python 3.11, FastAPI, Pydantic, Uvicorn.
- Эндпоинт метрик на `prometheus-client` (это не дашборд Grafana).
- В части сервисов в зависимостях Celery, Redis и PostgreSQL/SQLAlchemy. В демо состояние чаще лежит в памяти процесса.
- Тесты `pytest`.

Секретов в git нет. Ключи LLM и токены ботов читаются из окружения, по умолчанию пустые.

## Чего в репозитории нет

Нет каталогов `infra/`, `terraform/` и `ci/`. Нет схем ClickHouse, дашбордов Grafana, фронтенда и Terraform-манифестов.

## Roadmap

Kafka, Terraform, ClickHouse, Grafana, Loki, gRPC, GraphQL и Next.js в этот список не входят как готовые части. В `agent-fusion-hub` пакет `aiokafka` указан в `pyproject.toml`, но продюсера или консьюмера в коде нет: есть только настройка `kafka_bootstrap_servers`.

## Запуск

Нужен [Poetry](https://python-poetry.org/). Из каталога проекта, где лежит `pyproject.toml`:

```bash
poetry install
poetry run uvicorn app.main:app --reload
poetry run pytest
```

Исключения по пути к приложению:

- `delivery-flow-ops/services/api` и `ops-insight-platform/services/api` — тот же `uvicorn app.main:app`.
- `telemetry-command-center/api` — `uvicorn app.main:app` из этого каталога.
