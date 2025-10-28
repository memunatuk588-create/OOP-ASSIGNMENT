# Tuple of valid genres
GENRES = ("Fiction", "Non-Fiction", "Sci-Fi", "Fantasy", "Biography", "History")

# Dictionary of books: ISBN -> book details
books = {}

# List of members: each member is a dictionary
members = []

def add_book(isbn, title, author, genre, total_copies):
    if isbn in books:
        return "ISBN already exists."
    if genre not in GENRES:
        return "Invalid genre."
    books[isbn] = {
        "title": title,
        "author": author,
        "genre": genre,
        "total_copies": total_copies,
        "available_copies": total_copies
    }
    return "Book added successfully."

def add_member(member_id, name, email):
    for member in members:
        if member["member_id"] == member_id:
            return "Member ID already exists."
    members.append({
        "member_id": member_id,
        "name": name,
        "email": email,
        "borrowed_books": []
    })
    return "Member added successfully."

def search_books(keyword):
    results = []
    for isbn, details in books.items():
        if keyword.lower() in details["title"].lower() or keyword.lower() in details["author"].lower():
            results.append((isbn, details))
    return results

def update_book(isbn, title=None, author=None, genre=None, total_copies=None):
    if isbn not in books:
        return "Book not found."
    if genre and genre not in GENRES:
        return "Invalid genre."
    if title:
        books[isbn]["title"] = title
    if author:
        books[isbn]["author"] = author
    if genre:
        books[isbn]["genre"] = genre
    if total_copies is not None:
        books[isbn]["available_copies"] += total_copies - books[isbn]["total_copies"]
        books[isbn]["total_copies"] = total_copies
    return "Book updated successfully."

def update_member(member_id, name=None, email=None):
    for member in members:
        if member["member_id"] == member_id:
            if name:
                member["name"] = name
            if email:
                member["email"] = email
            return "Member updated successfully."
    return "Member not found."

def delete_book(isbn):
    if isbn not in books:
        return "Book not found."
    for member in members:
        if isbn in member["borrowed_books"]:
            return "Cannot delete: book is borrowed."
    del books[isbn]
    return "Book deleted successfully."

def delete_member(member_id):
    for member in members:
        if member["member_id"] == member_id:
            if member["borrowed_books"]:
                return "Cannot delete: member has borrowed books."
            members.remove(member)
            return "Member deleted successfully."
    return "Member not found."

def borrow_book(member_id, isbn):
    for member in members:
        if member["member_id"] == member_id:
            if len(member["borrowed_books"]) >= 3:
                return "Borrow limit reached."
            if isbn not in books or books[isbn]["available_copies"] == 0:
                return "Book not available."
            member["borrowed_books"].append(isbn)
            books[isbn]["available_copies"] -= 1
            return "Book borrowed successfully."
    return "Member not found."

def return_book(member_id, isbn):
    for member in members:
        if member["member_id"] == member_id:
            if isbn in member["borrowed_books"]:
                member["borrowed_books"].remove(isbn)
                books[isbn]["available_copies"] += 1
                return "Book returned successfully."
            return "Book not borrowed by member."
    return "Member not found."