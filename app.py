from pathlib import Path

from audio_scraper import AUDIO_BOOKS, audio_source_finder
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="Pip & Posy Audiobooks")

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


def book_at_index(index: int) -> dict:
    if index < 0 or index >= len(AUDIO_BOOKS):
        raise HTTPException(status_code=404, detail="Book not found")
    return AUDIO_BOOKS[index]


@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/books")
def get_books():
    return [{"name": book["name"], "index": i} for i, book in enumerate(AUDIO_BOOKS)]


@app.get("/audio/{index}")
def get_audio(index: int):
    book = book_at_index(index)
    audio_url = audio_source_finder(book["url"])
    if audio_url is None:
        raise HTTPException(
            status_code=502,
            detail="Could not resolve audio URL for this book",
        )
    return {"audio_url": audio_url}


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
