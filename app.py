from pathlib import Path
from pydantic import BaseModel
from audio_scraper import AUDIO_BOOKS, audio_source_finder
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="Pip & Posy Audiobooks")

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

class Book(BaseModel):
    name: str
    index: int

def book_at_index(index: int) -> Book:
    if index < 0 or index >= len(AUDIO_BOOKS):
        raise HTTPException(status_code=404, detail="Book not found")
    return Book(name=AUDIO_BOOKS[index]["name"], index=index)

def book_exists(name: str) -> bool:
    return name in [book["name"] for book in AUDIO_BOOKS]

@app.get("/")
def index():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/books")
def get_books():
    return [Book(name=book["name"], index=i) for i, book in enumerate(AUDIO_BOOKS)]


@app.get("/audio/{index}")
def get_audio(index: int):
    book = book_at_index(index)
    audio_url = audio_source_finder(AUDIO_BOOKS[book.index]["url"])
    if audio_url is None:
        raise HTTPException(
            status_code=502,
            detail="Could not resolve audio URL for this book",
        )
    return {"audio_url": audio_url}

@app.post("/books")
def add_book(name: str, url: str):
    if any(book["name"] == name for book in AUDIO_BOOKS):
        raise HTTPException(status_code=400, detail="Book already exists")
    AUDIO_BOOKS.append({"name": name, "url": url})
    return Book(name=name, index=[book["name"] for book in AUDIO_BOOKS].index(name))

@app.delete("/books/{index}")
def delete_book(index: int):
    if not book_exists(AUDIO_BOOKS[index]["name"]):
        raise HTTPException(status_code=404, detail="Book not found")
    AUDIO_BOOKS.pop(index)
    return Book(name=AUDIO_BOOKS[index]["name"], index=index)
    

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
