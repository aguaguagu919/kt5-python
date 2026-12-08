from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import Product
from .schemas import ProductCreate


def create_product(db: Session, data: ProductCreate, creator_id: int):
    product = Product(**data.model_dump(), creator_id=creator_id)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def list_products(db: Session):
    return db.scalars(select(Product).order_by(Product.id)).all()
