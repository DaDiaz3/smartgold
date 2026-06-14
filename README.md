# SmartGold Samples API

Production-ready прототип REST API для учета проб драгоценных металлов.

## Стек

- Python 3.10+
- FastAPI
- SQLAlchemy 2
- SQLite
- Pydantic
- Pytest
- Docker / Docker Compose

## Запуск локально

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API будет доступен на `http://localhost:8000`.

Документация FastAPI:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Переменные окружения

Файл `.env`:

```env
APP_NAME=SmartGold Samples API
DATABASE_URL=sqlite:///./smartgold.db
LOG_LEVEL=INFO
```

## Запуск через Docker Compose

```bash
docker compose up --build
```

SQLite база сохраняется в Docker volume `smartgold_data`.

## Тесты

```bash
pytest
```

## Эмулятор оборудования

Перед запуском эмулятора поднимите API, затем выполните:

```bash
python device_simulator.py --api-url http://localhost:8000 --count 20 --interval 2
```

По умолчанию скрипт создает 20 проб с интервалом 2 секунды.

## Основные endpoints

```text
POST   /samples
GET    /samples
GET    /samples/{id}
PATCH  /samples/{id}/status
GET    /reports/summary
GET    /health
```

## Примеры запросов

Создать пробу:

```bash
curl -X POST http://localhost:8000/samples \
  -H "Content-Type: application/json" \
  -d '{"sample_code":"SG-001","weight":12.5,"operator":"Ivan Petrov"}'
```

Изменить статус:

```bash
curl -X PATCH http://localhost:8000/samples/1/status \
  -H "Content-Type: application/json" \
  -d '{"status":"approved"}'
```

Получить сводный отчет:

```bash
curl http://localhost:8000/reports/summary
```
