import json

# ------- Book Class -------
class Book:
    def __init__(self, title, author, isbn, status="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status

    def issue(self):
        if self.status == "available":
            self.status = "issued"
            return True
        return False

    def return_book(self):
        if self.status == "issued":
            self.status = "available"
            return True
        return False

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "status": self.status
        }

    def __str__(self):
        return f"{self.title} | {self.author} | {self.isbn} | {self.status}"


# ------- Library Inventory -------
class Library:
    def __init__(self, file="catalog.json"):
        self.file = file
        self.books = []
        self.load()

    def load(self):
        try:
            with open(self.file, "r") as f:
                data = json.load(f)
                for b in data:
                    self.books.append(Book(**b))
        except:
            self.save()

    def save(self):
        with open(self.file, "w") as f:
            json.dump([b.to_dict() for b in self.books], f, indent=4)

    def add_book(self, title, author, isbn):
        self.books.append(Book(title, author, isbn))
        self.save()

    def search(self, title):
        return [b for b in self.books if b.title.lower() == title.lower()]

    def get_by_isbn(self, isbn):
        for b in self.books:
            if b.isbn == isbn:
                return b
        return None

    def show_all(self):
        for b in self.books:
            print(b)


# ------- Menu System -------
lib = Library()

while True:
    print("\n1. Add Book\n2. Issue Book\n3. Return Book\n4. View All\n5. Search\n6. Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        t = input("Title: ")
        a = input("Author: ")
        i = input("ISBN: ")
        lib.add_book(t, a, i)
        print("Book Added.")

    elif ch == "2":
        i = input("Enter ISBN: ")
        b = lib.get_by_isbn(i)
        if b and b.issue():
            lib.save()
            print("Book Issued.")
        else:
            print("Not available.")

    elif ch == "3":
        i = input("Enter ISBN: ")
        b = lib.get_by_isbn(i)
        if b and b.return_book():
            lib.save()
            print("Book Returned.")
        else:
            print("Not issued.")

    elif ch == "4":
        lib.show_all()

    elif ch == "5":
        t = input("Enter Title: ")
        res = lib.search(t)
        if res:
            for b in res: print(b)
        else:
            print("No book found.")

    elif ch == "6":
        print("Bye!")
        break

    else:
        print("Invalid Choice")