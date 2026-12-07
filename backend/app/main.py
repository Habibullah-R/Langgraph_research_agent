from fastapi import FastAPI
from app.config import settings


app = FastAPI()


@app.get("/")
async def root():
    return {"message": f"Hello World! {settings.APP_NAME}"}