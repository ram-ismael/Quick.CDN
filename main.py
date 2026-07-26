from fastapi import FastAPI
from loguru import logger
from fastapi.concurrency import asynccontextmanager
from src.controllers.UploadController import UploadController
from src.middleware.static import mount_static_folders
from src.config import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Código que antes estava no startup
    settings = get_settings()
    mount_static_folders(app, settings)
    logger.info(f"Static folders mounted: {settings.STATIC_FOLDERS}")

    yield  # Aqui o app está rodando

    # Código que antes estava no shutdown (se precisar)
    logger.info("Shutting down...")


app = FastAPI(
    title="Mini CDN - Upload Service",
    description="Simple secure cdn upload API",
    version="0.1.0",
    redoc_url="/redoc",
    docs_url="/docs",
    lifespan=lifespan,
)

upload_controller = UploadController()
app.include_router(upload_controller.router)
