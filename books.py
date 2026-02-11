from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "category": "Classic"},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee", "category": "Classic"},
    {"id": 3, "title": "1984", "author": "George Orwell", "category": "Dystopian"},
    {"id": 4, "title": "Pride and Prejudice", "author": "Jane Austen", "category": "Classic"},
    {"id": 5, "title": "The Catcher in the Rye", "author": "J.D. Salinger", "category": "Fiction"},
    {"id": 6, "title": "Wuthering Heights", "author": "Emily Brontë", "category": "Classic"},
    {"id": 7, "title": "Jane Eyre", "author": "Charlotte Brontë", "category": "Classic"},
    {"id": 8, "title": "The Hobbit", "author": "J.R.R. Tolkien", "category": "Fantasy"},
    {"id": 9, "title": "Moby Dick", "author": "Herman Melville", "category": "Adventure"},
    {"id": 10, "title": "War and Peace", "author": "Leo Tolstoy", "category": "Classic"},
    {"id": 11, "title": "The Odyssey", "author": "Homer", "category": "Epic"},
    {"id": 12, "title": "Great Expectations", "author": "Charles Dickens", "category": "Classic"},
    {"id": 13, "title": "Dune", "author": "Frank Herbert", "category": "Science Fiction"},
    {"id": 14, "title": "The Picture of Dorian Gray", "author": "Oscar Wilde", "category": "Classic"},
    {"id": 15, "title": "Frankenstein", "author": "Mary Shelley", "category": "Science Fiction"},
]

@app.get("/books")
async def read_all_books():
    return BOOKS


@app.get("/books/{book_id}")
async def read_book(book_id: int):
    for book in BOOKS:
        if book["id"] == book_id:
            return book
    return {"error": "Book not found"}


@app.get("/books/category/{category}")
async def read_books_by_category(category: str, author: str = None):
    books_in_category = [book for book in BOOKS if book["category"].lower() == category.lower()]
    if author:
        books_in_category = [book for book in books_in_category if book["author"].lower() == author.lower()]
    return books_in_category



@app.post("/create_books")
async def create_book(data=Body()):
    book = dict(data)
    book["id"] = len(BOOKS) + 1
    BOOKS.append(book)
    return book


@app.delete("/delete_books/{book_id}")
async def delete_book(book_id: int):
    for book in BOOKS:
        if book["id"] == book_id:
            BOOKS.remove(book)
            return {"message": "Book deleted"}
    return {"error": "Book not found"}



@app.put("/update_books/{book_id}")
async def update_book(book_id: int, data=Body):
    for book in BOOKS:
        if book["id"] == book_id:
            updated_book = dict(data)
            updated_book["id"] = book_id
            BOOKS[BOOKS.index(book)] = updated_book
            return updated_book
    return {"error": "Book not found"}