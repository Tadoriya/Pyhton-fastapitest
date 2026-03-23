from fastapi import FastAPI
from database import engine, Base
import routes.users as users_router
import routes.auth as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Users API",
    description="API REST avec FastAPI + SQLite + JWT + bcrypt",
    version="2.0.0"
)

app.include_router(auth_router.router, prefix="/auth", tags=["Auth"])
app.include_router(users_router.router, prefix="/users", tags=["Users"])


@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "message": "Bienvenue sur l'API Users 🚀"}
