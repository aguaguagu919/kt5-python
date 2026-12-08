# Каталог · Celery и GraphQL
Фоновая задача имитирует отправку уведомления о добавлении товара. Вариант Б — GraphQL на strawberry-graphql.

## Запуск
Python 3.12, Redis на localhost:6379. Установите зависимости командой `pip install -r requirements.txt`. Задайте JWT_SECRET случайной строкой длиной от 32 символов, например в PowerShell:

```powershell
$env:JWT_SECRET = python -c "import secrets; print(secrets.token_hex(32))"
python -m uvicorn app.main:app
```

Во втором терминале запустите отдельный процесс `python -m celery -A app.tasks.service:celery worker --pool=solo --loglevel=INFO`. Адреса брокера и хранилища результатов меняются через CELERY_BROKER_URL и CELERY_RESULT_BACKEND.

## Демонстрация
1. Откройте /docs. В POST /auth/register укажите email и password. Нажмите Authorize, в поле username введите email.
2. В POST /products отправьте `{"name":"Чай","price":"250.00","stock":5}`. API возвращает товар и task_id, пока отдельный worker выполняет двухсекундную задачу.
3. В GET /tasks/{task_id} сначала виден PENDING и result=null, после выполнения — SUCCESS и текст уведомления. В терминале worker появляется тот же текст.
4. Откройте /graphql. Выполните по очереди `{ products { name } }` и `{ products { id name price stock } }`. Оба запроса читают те же товары из SQLAlchemy. В первом ответе только названия, во втором — карточки для каталога. Клиент выбирает нужные поля без отдельного REST-маршрута для каждого представления.
