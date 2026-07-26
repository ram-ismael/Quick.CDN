from src.config import Settings
from fastapi import FastAPI
from starlette.staticfiles import StaticFiles


def mount_static_folders(app: FastAPI, settings: Settings) -> None:
    for folder in settings.STATIC_FOLDERS:
        dir_path = settings.UPLOAD_ROOT / folder
        dir_path.mkdir(parents=True, exist_ok=True)

        app.mount(
            f"/{folder}",
            StaticFiles(directory=str(dir_path), follow_symlink=True),
            name=f"static-{folder}",
        )
