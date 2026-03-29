class Library:

    # Constructor to initialize book details
    def __init__(self, book_name, author):
        self.book_name = book_name
        self.author = author
        self.available = True   # By default book is available

    # Method to check out a book
    def check_out(self):
        if self.available:
            self.available = False
            print(f"{self.book_name} has been issued.")
        else:
            print(f"{self.book_name} is currently not available.")

    # Method to return a book
    def return_book(self):
        self.available = True
        print(f"{self.book_name} has been returned.")

    # Method to display book details
    def display(self):
        status = "Available" if self.available else "Not Available"
        print("Book:", self.book_name)
        print("Author:", self.author)
        print("Status:", status)
        print("---------------------------")


# Creating book objects
book1 = Library("Python Basics", "Guido")
book2 = Library("Data Structures", "Mark")

# Display books
book1.display()
book2.display()

# Check out a book
book1.check_out()
book1.display()

# Return the book
book1.return_book()
book1.display()