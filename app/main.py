from fastapi import FastAPI
from app.modules.users.routes import router as users_router

app = FastAPI(title="RelayOps")

app.include_router(users_router)


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "RelayOps"}