from models import books, Book

def add_book(title, author, year):
    books.append(Book(title.strip(), author.strip(), year))
