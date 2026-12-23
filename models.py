class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.available = True

books = [
    Book("Абай жолы", "М. Әуезов", 1942),
    Book("Көшпенділер", "І. Есенберлин", 1976),
]
