from fastapi import APIRouter, Depends, UploadFile, HTTPException
from loguru import logger
from fastapi.responses import JSONResponse
from src.services.upload import save_uploaded_image, save_uploaded_video
from src.config import Settings
from src.dependencies import (
    get_app_settings,
    validate_image_upload,
    validate_video_upload,
)
from src.schemas import UploadResponse


class UploadController:
    def __init__(self):
        self.router = APIRouter(
            prefix="/cdn",
            tags=["Uploads"],
        )

        # EndPoints
        self.router.get("/friend")(self.friend)
        self.router.post("/flyer", response_model=UploadResponse)(self.upload_flyer)
        self.router.post("/news-video", response_model=UploadResponse)(
            self.upload_news_video
        )

    async def friend(self):
        return {"message": "Hello Friend!"}

    async def upload_flyer(
        self,
        file: UploadFile = Depends(validate_image_upload),
        settings: Settings = Depends(get_app_settings),
    ):
        try:
            public_path = await save_uploaded_image(file, settings, subfolder="flyers")

            full_url = f"{settings.BASE_URL}/{public_path}"  # ← adjust if needed (e.g. add base URL from settings)

            return UploadResponse(
                success=True, message="Image uploaded successfully", url=full_url
            )

        except HTTPException as e:
            return JSONResponse(
                status_code=e.status_code,
                content=UploadResponse(success=False, message=str(e.detail)).model_dump(
                    by_alias=True
                ),
            )
        except Exception as exc:
            logger.exception("Unexpected upload error: ", exc)
            return JSONResponse(
                status_code=500,
                content=UploadResponse(
                    success=False, message="Internal server error"
                ).model_dump(by_alias=True),
            )

    async def upload_news_video(
        self,
        file: UploadFile = Depends(validate_video_upload),
        settings: Settings = Depends(get_app_settings),
    ):
        try:
            public_path = await save_uploaded_video(
                file, settings, subfolder="news/videos"
            )
            full_url = f"{settings.BASE_URL}/{public_path}"

            return UploadResponse(
                success=True, message="Video uploaded successfully", url=full_url
            )

        except HTTPException as e:
            return JSONResponse(
                status_code=e.status_code,
                content=UploadResponse(
                    success=False, message=str(e.detail), url=None
                ).model_dump(by_alias=True),
            )

        except Exception as exc:
            logger.exception("Unexpected video upload error", exc)
            return JSONResponse(
                status_code=500,
                content=UploadResponse(
                    success=False, message="Internal server error", url=None
                ).model_dump(by_alias=True),
            )
