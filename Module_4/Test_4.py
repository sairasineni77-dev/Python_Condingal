class LibraryItem:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display_info(self):
        print(f"Item: {self.title} by {self.author}")

class Book(LibraryItem):
    total_books = 0

    def __init__(self, title, author):
        super().__init__(title, author)
        self.__is_borrowed = False
        Book.total_books += 1

    def get_status(self):
        return "Borrowed" if self.__is_borrowed else "Available"

    def borrow(self):
        if not self.__is_borrowed:
            self.__is_borrowed = True
            print(f"You have borrowed '{self.title}' by {self.author}.")
        else:
            print(f"Sorry, '{self.title}' is already borrowed.")

    def return_book(self):
        if self.__is_borrowed:
            self.__is_borrowed = False
            print(f"Thank you for returning '{self.title}'.")
        else:
            print(f"'{self.title}' was not borrowed.")

    def display_info(self):
        print(f"Book: '{self.title}' by {self.author} - Status: {self.get_status()}")

    def __str__(self):
        return f"Title: {self.title} Author: {self.author} Status: {self.get_status()}"

book1 = Book("1984", "George Orwell")
book2 = Book("To Kill a Mockingbird", "Harper Lee")
book3 = Book("The Hobbit", "J.R.R. Tolkien")

print(f"Total books in library: {Book.total_books}\n")

book1.borrow()
book2.borrow()
book1.return_book()

book3.borrow()
book3.return_book()

print("\n--- Current Library Catalog ---")
for book in [book1, book2, book3]:
    print(book)
