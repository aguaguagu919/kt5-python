from decimal import Decimal
import strawberry
from sqlalchemy.orm import Session
from strawberry.fastapi import GraphQLRouter

from app.db import engine
from .service import list_products


@strawberry.type
class CatalogProduct:
    id: int
    name: str
    price: Decimal
    stock: int


@strawberry.type
class Query:
    @strawberry.field
    def products(self) -> list[CatalogProduct]:
        with Session(engine) as db:
            return [CatalogProduct(id=p.id, name=p.name, price=p.price, stock=p.stock)
                    for p in list_products(db)]


router = GraphQLRouter(strawberry.Schema(query=Query))
