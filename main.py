from fastapi import FastAPI
from database import Base, engine
from routers import auth_router, project_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="RBAC Project API")

app.include_router(auth_router.router)
app.include_router(project_router.router)