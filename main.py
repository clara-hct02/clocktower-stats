from fastapi import FastAPI
from routes import stats, uploads
from db import connect

app = FastAPI()

app.include_router(stats.router)
app.include_router(uploads.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}