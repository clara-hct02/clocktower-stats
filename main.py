from fastapi import FastAPI
from routes import stats
from db import connect
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

BASE_DIR = Path(__file__).parent

app = FastAPI()

app.mount("/static", StaticFiles(directory=BASE_DIR / "frontend"), name="static")

app.include_router(stats.router)

@app.get("/")
async def root():
    return FileResponse("frontend/index.html")