from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.auth.models import User
from app.auth.service import get_current_user
from app.db import get_db
from app.tasks.service import notify_catalog
from .schemas import CreatedProduct, ProductCreate, ProductView
from .service import create_product, list_products

router = APIRouter(prefix="/products", tags=["Товары"])


@router.get("", response_model=list[ProductView])
def products(db: Session = Depends(get_db)):
    return list_products(db)


@router.post("", response_model=CreatedProduct, status_code=201)
def create(data: ProductCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    product = create_product(db, data, user.id)
    task = notify_catalog.delay(product.id, product.name)
    return CreatedProduct(**ProductView.model_validate(product).model_dump(), task_id=task.id)
