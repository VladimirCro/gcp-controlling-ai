import os
from fastapi import FastAPI

from app.api.routes_health import router as health_router
from app.api.routes_chat import router as chat_router
from app.core.logging import configure_logging
from app.core.request_context import RequestContextMiddleware

def create_app() -> FastAPI:
    configure_logging()

    app = FastAPI(title="GCP Controlling AI")

    app.add_middleware(RequestContextMiddleware)

    @app.get("/")
    def root():
        return {"service": "GCP Controlling AI", "health": "/health", "docs": "/docs"}

    app.include_router(health_router)
    app.include_router(chat_router)
    return app

app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
