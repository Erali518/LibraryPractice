from models import books
from library import add_book
from search import search
from borrow import borrow, give_back

add_book("  Ұшқан ұя  ", "Б. Момышұлы", 1975)
print("Іздеу:", search("ұя"))
print(borrow(books[-1]))
print(borrow(books[-1]))
print(give_back(books[-1]))
for title, year in [("", 2000), ("Тест", 3000)]:
    try:
        add_book(title, "Автор", year)
    except ValueError as e:
        print("Қате:", e)
