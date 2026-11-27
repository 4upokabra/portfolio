# Chat Sentinel

API инцидентов из командных чатов. Боты Telegram (`aiogram`) и Slack (`slack-bolt`) — заготовки: без токенов в окружении они не подключаются к сетям. Выгрузка в Google Sheets пишет событие в лог и никуда его не отправляет.

## Стек в коде

- Python 3.11, FastAPI, Pydantic
- SQLAlchemy-модели и настройка PostgreSQL в конфиге
- Celery и Redis указаны как брокер
- `prometheus-client`
- `pytest`

## Запуск

```bash
poetry install
poetry run uvicorn app.main:app --reload
poetry run pytest
```

Токены ботов читаются из окружения с префиксом `CS_` (`CS_TELEGRAM_BOT_TOKEN`, `CS_SLACK_BOT_TOKEN`). В git их нет.

## Roadmap

Боевые коннекторы Telegram/Slack, настоящий экспорт в Google Sheets, Redis Streams, дашборд и веб-интерфейс в этом дереве не сделаны.
