from fastapi import Body, FastAPI

app = FastAPI()

BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'science'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'history'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]

@app.get("/books")
async def read_all_books():
    return BOOKS

@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book
    return {"error": "Book not found"}

@app.get("/books/")
async def read_category_by_query(category: str):
    return [book for book in BOOKS if book.get('category').casefold() == category.casefold()]

@app.get("/books/{book_author}/")
async def read_author_category_by_query(book_author: str, category: str):
    return [
        book for book in BOOKS
        if book.get('author').casefold() == book_author.casefold()
        and book.get('category').casefold() == category.casefold()
    ]

@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
    return {"message": "Book added successfully", "book": new_book}

@app.put("/books/update_book")
async def update_book(updated_book=Body()):
    for i, book in enumerate(BOOKS):
        if book.get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book
            return {"message": "Book updated successfully", "book": updated_book}
    return {"error": "Book not found"}

@app.delete("/books/delete_book/{book_title}")
async def delete_book(book_title: str):
    for i, book in enumerate(BOOKS):
        if book.get('title').casefold() == book_title.casefold():
            deleted = BOOKS.pop(i)
            return {"message": "Book deleted successfully", "book": deleted}
    return {"error": "Book not found"}

@app.get("/books/byauthor/{author}")
async def read_books_by_author_path(author: str):
    books_to_return = [book for book in BOOKS if book.get('author').casefold() == author.casefold()]
    return books_to_return if books_to_return else {"error": "No books found for this author"}
