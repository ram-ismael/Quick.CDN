from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path
from functools import lru_cache


class Settings(BaseSettings):
    ENV: str = "development"

    BASE_URL: str = "http://localhost:8000"

    # Base directory for uploads (relative to project root)
    UPLOAD_ROOT: Path = Path(__file__).resolve().parents[1] / "uploads"

    STATIC_FOLDERS: tuple[str, ...] = ("flyers", "news/videos", "news/images")

    MAX_UPLOADED_BYTES: int = 10 * 1024 * 1024  # 10 MiB

    ALLOWED_IMAGE_EXTENSIONS: frozenset[str] = frozenset(
        {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp", ".tiff"}
    )

    ALLOWED_VIDEO_EXTENSIONS: frozenset[str] = frozenset(
        {".mp4", ".mov", ".avi", ".mkv", ".webm", ".flv", ".wmv"}
    )

    ALLOWED_IMAGE_CONTENT_TYPES: frozenset[str] = frozenset(
        {
            "image/jpeg",
            "image/jpg",
            "image/png",
            "image/gif",
            "image/webp",
            "image/bmp",
            "image/tiff",
        }
    )

    ALLOWED_VIDEO_CONTENT_TYPES: frozenset[str] = frozenset(
        {
            "video/mp4",
            "video/quicktime",
            "video/x-msvideo",
            "video/x-matroska",
            "video/webm",
            "video/x-flv",
            "video/x-ms-wmv",
        }
    )

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False, extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
