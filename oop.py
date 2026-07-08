class Book:
    def __init__(self, title, author, year, checked_out=False):
        self.title = title
        self.author = author
        self.year = year
        self.checked_out = 0  # Use a counter instead of a boolean

    def is_passing(self):
        return self.checked_out
    

    def check_out(self):
        if self.checked_out:
            print(f"{self.title} is already checked out.")
        else:
            self.checked_out = True
            print(f"{self.title} has been checked out.")

         
    #def check_out(self):
        #self.checked_out = True

    def return_book(self): 
        self.checked_out = False

    def __repr__(self):
        status = "checked out" if self.checked_out else "available"
        return f"title: {self.title}, author: {self.author}, status: {status}"

#Validation: year must be a positive integer

#if not isinstance(self.year, int) or self.year <= 0:
    #raise ValueError("Year must be a positive integer")

class EBook(Book): 
    def __init__(self, title, author, year, file_size_mb):
        super().__init__(title, author, year)
        self.file_size = file_size_mb
        self.checked_out = 0  # Use a counter instead of a boolean
#how do i use a counter--(hint: use a counter instead of a boolean)
    def __repr__(self):
        #return (
            #f"Ebook({self.title}", {self.author}, {self.year}, "
            #f"{self.file_size_mb} MB) [{self.checkout_count} active checkout]
        #)
        status = "checked out" if self.checked_out else "available"
        return f"title: {self.title}, author: {self.author}, file size: {self.file_size}MB, status: {status}"

    def check_out(self):
        self.checked_out += 1
        print(f"{self.title} has been checked out. Total checkouts: {self.checked_out}")
        
class Catalog:
    def __init__(self):
        self.books = []
    
    def add_book(self, book):
        self.books.append(book)
    
    def search_by_author(self, author):
        return [book for book in self.books if book.author == author]
    def search_by_title(self, keyword):
        return [book for book in self.books if keyword.lower() in book.title.lower()]
    def get_available_books(self):
        return [book for book in self.books if not book.checked_out]
    def summary(self):
        total_books = len(self.books)
        checked_out_books = len([book for book in self.books if book.
        checked_out])
        available_books = total_books - checked_out_books
        return f"Total books: {total_books}, Checked out: {checked_out_books}, Available: {available_books}"

print("=" * 60)
print("----  CATALOG SUMMARY  ----")
print("=" * 60)


catalog = Catalog()
catalog.add_book(Book("Python Crash Course", "Eric Matthes", 2019))
catalog.add_book(Book("Clean Code", "Robert Martin", 2008))
catalog.add_book(EBook("AI Engineering", "Chip Huyen", 2025, 15.2))

# Search
results = catalog.search_by_title("python")
print(results)  # Should find "Python Crash Course"
results = catalog.search_by_title("Clean Code")
print(results)
results = catalog.search_by_title("AI Engineering")
print(results)



# Check out
catalog.books[0].check_out()
available = catalog.get_available_books()
print(f"Available: {len(available)} books")
 