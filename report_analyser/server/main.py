from contextlib import asynccontextmanager

from api import upload_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from utils.logger import LoggingMiddleware, log_setup


@asynccontextmanager
async def lifespan(app: FastAPI):
    log_setup()

    yield


app = FastAPI(
    title="Infographic Generator",
    version="0.0.1",
    lifespan=lifespan,
)

app.add_middleware(LoggingMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router=upload_router, prefix="/v1")
