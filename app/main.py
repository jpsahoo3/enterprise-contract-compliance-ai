# app/main.py

from fastapi import FastAPI

from app.api.routes import router


def create_app():
    """
    Application factory pattern.
    """

    app = FastAPI(
        title="Enterprise Contract Compliance Assistant",
        version="1.0.0",
        description="Production-grade GenAI RAG system for legal contract analysis"
    )

    app.include_router(router)

    return app


app = create_app()