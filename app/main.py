from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.rotas import saude
from app.core.config import settings


def criar_app() -> FastAPI:
    app = FastAPI(title=settings.app_nome, version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origens,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(saude.router)
    # Registre aqui as rotas novas: app.include_router(itens.router)
    return app


app = criar_app()
