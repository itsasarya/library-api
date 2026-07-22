from fastapi import FastAPI
from app.routers import books

app = FastAPI()

app.include_router(books.book_router, prefix="/api/v1", tags=["books"])

@app.get("/")
async def root():
    return {"Library API":"running"}
