from fastapi import FastAPI
from contextlib import asynccontextmanager
from sqlalchemy.orm import Session

# Config Imports
from pmProject.Apis.ApiMethods import router
from pmProject.Config.config import settings
from pmProject.Adapters.Database.db import SessionLocal, engine, Base



# Models Import
from pmProject.Models.user import User


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event: inicializa banco e dados teste.
    """
    print(f"App: {settings.APP_NAME} | Env: {settings.ENV} | DB: {settings.DATABASE_URL}")
    print(f"Running {settings.APP_NAME} in {settings.ENV} mode...")

    yield
    
    # Lifespan de shutdown (se quiser limpar algo)
    print(f"{settings.APP_NAME} shutting down...")


# Cria a aplicação FastAPI
app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)


# Rota de teste
@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.APP_NAME}!"}


# Inclui o roteador da API
app.include_router(router)


# Rodar o Uvicorn
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("pmProject.main:app", host="localhost", port=8000, reload=True)
