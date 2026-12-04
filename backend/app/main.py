from fastapi import FastAPI

from .core.db import engine, Base
from .api.auth import router as auth_router

app = FastAPI(title="Auth Service")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


app.include_router(auth_router)


@app.get("/health")
def health():
    return {"status": "ok"}