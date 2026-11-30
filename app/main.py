import os
import socket
from datetime import datetime, timezone

from fastapi import FastAPI

app = FastAPI(title="DevOps Demo App", version=os.getenv("APP_VERSION", "dev"))


@app.get("/healthz")
def healthz():
    """Liveness probe: процесс жив и отвечает."""
    return {"status": "ok"}


@app.get("/readyz")
def readyz():
    """Readiness probe: приложение готово принимать трафик."""
    return {"status": "ready"}


@app.get("/")
def root():
    """Корневой эндпоинт — чтобы было что показать в браузере/curl."""
    return {
        "message": "Hello from DevOps demo app",
        "version": os.getenv("APP_VERSION", "dev"),
        "hostname": socket.gethostname(),
        "time": datetime.now(timezone.utc).isoformat(),
    }