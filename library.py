from models import books, Book

def add_book(title, author, year):
    if not title.strip() or not 1450 <= year <= 2026:
        raise ValueError("Кітап атауы немесе жылы қате")
    books.append(Book(title.strip(), author.strip(), int(year)))
