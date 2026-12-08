import os
import time
from celery import Celery

broker = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
celery = Celery("catalog", broker=broker,
                backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1"))
celery.conf.update(task_serializer="json", result_serializer="json", accept_content=["json"],
                   result_expires=86400)


@celery.task
def notify_catalog(product_id: int, name: str):
    """Имитация медленной отправки уведомления о новой позиции."""
    time.sleep(2)
    message = f"В каталог добавлен товар №{product_id}: {name}"
    print(message, flush=True)
    return message


def task_status(task_id):
    task = celery.AsyncResult(str(task_id))
    return {"status": task.state, "result": task.result if task.successful() else None}
