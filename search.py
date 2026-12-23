from models import books

def search(text):
    return [b.title for b in books if text.lower() in b.title.lower()]
