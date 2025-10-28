from operations import *

# Add books
print(add_book(isbn="001", title="Intro to Python", author="Alice Smith", genre="Fiction", total_copies=3))
print(add_book(isbn="002", title="Advanced Python", author="John Doe", genre="Non-Fiction", total_copies=4))
print(add_book(isbn="003", title="Sci-Fi Adventures", author="E. Clarke", genre="Sci-Fi", total_copies=2))

# Add members
print(add_member(member_id="U001", name="Jane Doe", email="jane@example.com"))
print(add_member(member_id="U002", name="Jane Doe", email="jan@example.com"))

# Search Books
print("\nSearch results for 'Python':")
search_results = search_books("Python")
for result in search_results:
    print(result)

# Borrowing books:
print("\nBorrowing books:")
print(borrow_book(member_id="U001", isbn="001"))
print(borrow_book(member_id="U001", isbn="002"))
print(borrow_book(member_id="U001", isbn="003"))
print(borrow_book(member_id="U001", isbn="003")) # Should fail (limit reached)

# Returning books
print("\nReturning a book:")
print(return_book(member_id="U001", isbn="002"))