from pydantic import BaseModel, Field


class UploadResponse(BaseModel):
    success: bool = Field(serialization_alias="isSuccess")
    message: str
    url: str | None = None
