from fastapi import UploadFile, HTTPException, status
from src.config import Settings
from pathlib import Path
import uuid
from loguru import logger


async def save_uploaded_image(
    file: UploadFile, settings: Settings, subfolder: str = "flyres"
) -> str:
    """
    Saves file ->> returns relative public path (/flyers/xxx.jpg)
    """
    upload_dir = settings.UPLOAD_ROOT / subfolder
    upload_dir.mkdir(parents=True, exist_ok=True)

    if not file.filename:
        raise HTTPException(400, "Filename is required")

    ext = Path(file.filename).suffix.lower()
    safe_filename = f"{uuid.uuid4().hex}{ext}"
    target_path = upload_dir / safe_filename

    total_bytes = 0

    try:
        contents = await file.read()
        chunk_size = 32768  # 32 KiB

        with target_path.open("wb") as f:
            for i in range(0, len(contents), chunk_size):
                chunk = contents[i : i + chunk_size]
                total_bytes += len(chunk)

                if total_bytes > settings.MAX_UPLOADED_BYTES:
                    target_path.unlink(missing_ok=True)
                    raise HTTPException(
                        status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                        f"File too large (max {settings.MAX_UPLOADED_BYTES // (1024 * 1024)} MB)",
                    )

                f.write(chunk)

        return f"{subfolder}/{safe_filename}"

    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Failed to save image")
        if target_path.exists():
            target_path.unlink(missing_ok=True)
        raise HTTPException(500, "Failed to process upload") from exc
    finally:
        await file.close()


async def save_uploaded_video(
    file: UploadFile, settings: Settings, subfolder: str = "news/videos"
) -> str:
    upload_dir = settings.UPLOAD_ROOT / subfolder
    upload_dir.mkdir(parents=True, exist_ok=True)

    if not file.filename:
        raise HTTPException(400, "Filename is required")

    ext = Path(file.filename).suffix.lower()
    safe_filename = f"{uuid.uuid4().hex}{ext}"
    target_path = upload_dir / safe_filename

    total_bytes = 0

    try:
        with target_path.open("wb") as f:
            while True:
                chunk = await file.read(32768)
                if not chunk:
                    break
                total_bytes += len(chunk)
                if total_bytes > settings.MAX_UPLOADED_BYTES:
                    target_path.unlink(missing_ok=True)
                    raise HTTPException(
                        status.HTTP_431_REQUEST_HEADER_FIELDS_TOO_LARGE,
                        f"File too large (max {settings.MAX_UPLOADED_BYTES // (1024 * 1024)} MB)",
                    )
                f.write(chunk)

        return f"{subfolder}/{safe_filename}"

    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Failed to save video")
        if target_path.exists():
            target_path.unlink(missing_ok=True)
        raise HTTPException(500, "Failed to ptocess video upload") from exc
    finally:
        await file.close()
