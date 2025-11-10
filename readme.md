## incidents_api_topdoer 

Тестовое задание для ucar/topdoer. Формулировка задания - в файле ```task.md```

### Как запустить

Запускал под ubuntu 24.04.3, версия python - 3.12.
Скопируйте репозиторий, и последовательно выполните команды для установки всех зависимостей:

```
python3.12 -m venv env
./env/bin/python -m pip install -r requirements.txt
```

Запуск приложения:
```
./env/bin/python app.py
```

Сервис будет доступен на http://localhost:5000.

### Примеры запросов

1. Создать инцидент
```
curl -X POST http://127.0.0.1:5000/incidents -H 'Content-Type: application/json' -d '{"description":"Самокат ID 123 не в сети","source":"monitoring"}'
```

Ответ (201):
```json
{
    "created_at": "2025-11-10T08:37:01.238576",
    "description": "Самокат ID 123 не в сети",
    "id": 1,
    "source": "monitoring",
    "status": "open"
}
```

2. Получить инциденты (все или по статусу)

GET /incidents?status=open
```
curl -X GET http://127.0.0.1:5000/incidents?status=open -H 'Content-Type: application/json'
```
Ответ (200):
```json

[
    {
        "created_at": "2025-11-10T08:37:01.238576",
        "description": "Самокат ID 123 не в сети",
        "id": 1,
        "source": "monitoring",
        "status": "open"
    }
]
```

3. Обновить статус

PATCH /incidents/1
```
curl -X PATCH http://127.0.0.1:5000/incidents/1 -H 'Content-Type: application/json' -d '{"status": "in_progress"}'
```

Ответ (200):
```json
[
    {
        "created_at": "2025-11-10T08:37:01.238576",
        "description": "Самокат ID 123 не в сети",
        "id": 1,
        "source": "monitoring",
        "status": "open"
    }
]
```

Если инцидент не найден — вернётся 404:
```json

{"error": "Incident not found"}
```

### Особенности реализации

    Валидация через Marshmallow: проверка длины, обязательных полей, допустимых статусов.

    SQLite — простая встраиваемая БД, не требует сервера.

    REST-стиль: чёткие эндпоинты, HTTP‑статусы.

    JSON — единый формат обмена.

    Ошибки — понятные сообщения и коды.

    Время — хранится в UTC, возвращается в ISO‑формате.

    Статусы (на выбор):

        open — новый инцидент
    
        in_progress — в работе
    
        resolved — решён
    
        closed — закрыт

### Что можно добавить (по желанию)

    Разделение кода на уровни (транспортный уровень, бизнес-логика).

    Более серьёзную СУБД (если/когда сервис выйдет из стадии MVP).

    Аутентификацию (JWT/API‑ключ).

    Пагинацию для списка инцидентов.

    Логирование действий.

    Миграции (Alembic).

    Тесты (pytest).

    Docker‑контейнер.