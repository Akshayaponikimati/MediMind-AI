from contextlib import asynccontextmanager
from fastapi import FastAPI

from .database import engine, Base
from . import models
from .routers import medicines, history, chatbot, users
from .utils.scheduler import start_scheduler, stop_scheduler
from fastapi.middleware.cors import CORSMiddleware


Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()

    yield

    stop_scheduler()


app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "Welcome to MediMind AI!"}


app.include_router(medicines.router)
app.include_router(history.router)
app.include_router(chatbot.router)
app.include_router(users.router)
