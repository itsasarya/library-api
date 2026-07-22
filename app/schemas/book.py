from pydantic import BaseModel, Field


class BookCreate(BaseModel):
    title: str = Field(min_length=1, description="Title cannot be empty")
    author: str = Field(min_length=1, description="Author cannot be empty")
    isbn: str = Field(min_length=1, description="ISBN cannot be empty")
    quantity: int = Field(gt=0, description="Quantity must be greater than zero")


class BookResponse(BookCreate):
    id: str


class BookUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, description="Title cannot be empty")
    author: str | None = Field(None, min_length=1, description="Author cannot be empty")
    quantity: int | None = Field(
        None, gt=0, description="Quantity must be greater than zero"
    )
