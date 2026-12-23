def borrow(book):
    if not book.available:
        return "Кітап берілген"
    book.available = False
    return "Кітап берілді"

def give_back(book):
    book.available = True
    return "Кітап қайтарылды"
