from src.config import get_settings, Settings
from fastapi import Depends, UploadFile, HTTPException
from pathlib import Path


def get_app_settings() -> Settings:
    return get_settings()


def validate_image_upload(
    file: UploadFile, settings: Settings = Depends(get_app_settings)
) -> UploadFile:
    if not file.filename:
        raise HTTPException(400, "Filename is required")

    ext = Path(file.filename).suffix.lower()
    if ext not in settings.ALLOWED_IMAGE_EXTENSIONS:
        raise HTTPException(
            400,
            f"Invalid extension. Allowed: {', '.join(sorted(settings.ALLOWED_IMAGE_EXTENSIONS))}",
        )

    ct = file.content_type
    if not ct or ct.lower() not in settings.ALLOWED_IMAGE_CONTENT_TYPES:
        raise HTTPException(400, "Invalid content type - only images allowed")

    return file


def validate_video_upload(
    file: UploadFile, settings: Settings = Depends(get_app_settings)
) -> UploadFile:
    if not file.filename:
        raise HTTPException(400, "Filename is required")

    ext = Path(file.filename).suffix.lower()
    if ext not in settings.ALLOWED_VIDEO_EXTENSIONS:
        raise HTTPException(
            400,
            f"Invalid extension. Allowed: {', '.join(sorted(settings.ALLOWED_VIDEO_EXTENSIONS))}",
        )

    ct = file.content_type
    if not ct or ct.lower() not in settings.ALLOWED_VIDEO_CONTENT_TYPES:
        raise HTTPException(400, "Invalid content type - only video allowed")

    return file
