from operations import *


def test_add_book():
    result = add_book(isbn="101", title="Test Book", author="Test Author", genre="Fiction", total_copies=2)
    assert result == "Book added successfully."
    assert "101" in books


def test_add_member():
    result = add_member(member_id="M101", name="Test Member", email="test@example.com")
    assert result == "Member added successfully."
    assert any(m["member_id"] == "M101" for m in members)


def test_borrow_book_limit():
    add_book(isbn="102", title="Borrow Limit Book", author="Author A", genre="Non-Fiction", total_copies=3)
    add_member(member_id="M102", name="Limit Tester", email="limit@example.com")

    borrow_book(member_id="M102", isbn="101")
    borrow_book(member_id="M102", isbn="102")

    # Should fail (limit reached)
    result = borrow_book(member_id="M102", isbn="102")
    assert result == "Borrow limit reached." or result == "Book not available."


def test_return_book():
    result = return_book(member_id="M102", isbn="101")
    assert result == "Book returned successfully."
    assert "101" not in next(m for m in members if m["member_id"] == "M102")["borrowed_books"]


def test_delete_member_with_books():
    result = delete_member("M102")
    assert result == "Cannot delete: member has borrowed books."


# Run all tests
test_add_book()
test_add_member()
test_borrow_book_limit()
test_return_book()
test_delete_member_with_books()

print("All tests passed successfully.")