from fastapi import FastAPI
from src.core.settings import settings   

def create_app():
    app = FastAPI(
        title=settings.app_name,         
        version=settings.app_version     
    )
    return app