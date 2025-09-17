class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def read(self):
        return f"Reading '{self.title}' by {self.author}."

class ComicBook(Book):
    def __init__(self, title, author, pages, illustrator):
        super().__init__(title, author, pages)
        self.illustrator = illustrator

    def read(self):
        return f"Enjoying the comic '{self.title}' illustrated by {self.illustrator}."

novel = Book("1984", "George Orwell", 328)
comic = ComicBook("Spider-Man", "Stan Lee", 40, "Steve Ditko")

print(novel.read())       
print(comic.read())       
