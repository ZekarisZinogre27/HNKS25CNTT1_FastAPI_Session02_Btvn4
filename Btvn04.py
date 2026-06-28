books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": -3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design","quantity": 2}
]

from fastapi import FastAPI

app = FastAPI()


def sort_the_books(books):
    the_not_missing_and_under_zero_quantity = [book for book in books if book.get("quantity", None) != None and (book.get("quantity", 0) >= 0 and book.get("quantity", 0) <= 5)]
    the_title = "Không có sách nào sắp hết hàng" if not the_not_missing_and_under_zero_quantity else "Danh sách sách sắp hết hàng"
    return (the_not_missing_and_under_zero_quantity, the_title)

@app.get("/books/low-stock")
def get_the_books_low_stock():
    result, title = sort_the_books(books)
    return{
        "message": title,
        "data": result
    }