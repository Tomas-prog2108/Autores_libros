import os
from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import db
from vistas import router as vistas_router
from fastapi.staticfiles import StaticFiles



DATABASE_URL = "postgresql://neondb_owner:npg_tCciRKl60Uzx@ep-polished-sun-aq1cq86x-pooler.c-8.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"


@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.connect(DATABASE_URL)
    yield
    await db.close()


app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(vistas_router)