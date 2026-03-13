from fastapi import FastAPI
from sqlmodel import SQLModel

app = FastAPI()


@app.get("/health/")
def check_health():
    return {"msg": "Service is healthy"}
