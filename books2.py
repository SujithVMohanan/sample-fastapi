from typing import Optional

from fastapi import FastAPI, Body, Query, HTTPException
from pydantic import BaseModel, Field
from starlette import status

app = FastAPI()

class Book:
    def __init__(self,id:int, title:str, author:str,description:str):
        self.id    = id
        self.title = title
        self.author = author
        self.description = description



BOOKS = [
    Book(1, "The Great Gatsby", "F. Scott Fitzgerald", "Classic"),
    Book(2, "To Kill a Mockingbird", "Harper Lee", "Classic"),
    Book(3, "1984", "George Orwell", "Dystopian"),
    Book(4, "Pride and Prejudice", "Jane Austen", "Romance"),
    Book(5, "Moby-Dick", "Herman Melville", "Classic"),
    Book(6, "The Catcher in the Rye", "J.D. Salinger", "Classic"),
    Book(7, "The Hobbit", "J.R.R. Tolkien", "Fantasy"),
    Book(8, "Harry Potter and the Sorcerer’s Stone", "J.K. Rowling", "Fantasy"),
    Book(9, "The Alchemist", "Paulo Coelho", "Fiction"),
    Book(10, "The Lord of the Rings", "J.R.R. Tolkien", "Fantasy"),
    Book(11, "Dune", "Frank Herbert", "Science Fiction"),
    Book(12, "Great Expectations", "Charles Dickens", "Classic"),
    Book(13, "The Picture of Dorian Gray", "Oscar Wilde", "Classic"),
    Book(14, "Frankenstein", "Mary Shelley", "Science Fiction"),
    Book(15, "Brave New World", "Aldous Huxley", "Dystopian"),
]


@app.get("/",status_code=status.HTTP_200_OK)
async def read_all_books():
    return BOOKS

@app.get("/books/{id}")
async def get_books_by_id(id:int):
    print(id)
    return BOOKS[id]

@app.post("/create_books")
async def create_books(data=Body()):
    BOOKS.append(data)


class BookRequestBody(BaseModel): # normal validation
    id:int
    title:str
    author:str
    description:str


@app.post("/books-validated-creation")
async def create_book_using_validation(data:BookRequestBody):
    data = Book(**data.dict())
    BOOKS.append(data)


class BookRequest(BaseModel):  # normal validation

    id: Optional[int]
    title: str = Field(max_digits=10, min_length=1)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1)


    model_config = {
        "json_schema_extra":{
            "example":{
                "title":"Book title",
                "author":"Book author",
                "description":"Book description",
            }
        }
    }


@app.post("/books-validated-creation-using-fields")
async def create_book_using_validation(data:BookRequest):
    print("data :: ", data)
    data = Book(**data.dict())
    BOOKS.append(data)



@app.get("/get-books",status_code=status.HTTP_200_OK)
async def get_books(
    id: Optional[int] = Query(None),
    title: Optional[str] = Query(None),
    author: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
):
    results = BOOKS

    if id is not None:
        results = [b for b in results if b.id == id]

    if title:
        results = [b for b in results if title.lower() in b.title.lower()]

    if author:
        results = [b for b in results if author.lower() in b.author.lower()]

    if category:
        results = [b for b in results if category.lower() in b.category.lower()]

    if not results:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

    return results
