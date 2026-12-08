import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.auth.router import limiter, router
from app.auth.service import key
from app.db import Base, engine


@asynccontextmanager
async def lifespan(app):
    key()
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Каталог · защищённый API", lifespan=lifespan)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(CORSMiddleware, allow_origins=[os.getenv("WEB_ORIGIN", "http://localhost:5173")],
                   allow_methods=["GET", "POST"], allow_headers=["Authorization", "Content-Type"])
app.include_router(router)

from app.products.graphql import router as graphql_router
from app.products.router import router as products_router
from app.tasks.router import router as tasks_router

app.include_router(products_router)
app.include_router(tasks_router)
app.include_router(graphql_router, prefix="/graphql")
