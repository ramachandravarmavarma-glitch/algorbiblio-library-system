import os
import tempfile
import sqlite3
import pytest
from database.db import (
    init_db,
    create_book,
    get_all_books,
    get_book_by_id,
    update_book,
    delete_book,
    get_dashboard_stats,
    get_recent_activities
)

@pytest.fixture
def temp_db():
    fd, path = tempfile.mkstemp(suffix='.db')
    os.close(fd)
    init_db(path)
    yield path
    if os.path.exists(path):
        os.remove(path)

def test_database_crud(temp_db):
    # 1. Create
    b_id = create_book(501, "Algorithms in Python", "Guido", "Algorithms", 2023, "978-1111111111", "Available", db_path=temp_db)
    assert b_id is not None

    # 2. Read
    book = get_book_by_id(b_id, db_path=temp_db)
    assert book is not None
    assert book['book_id'] == 501
    assert book['title'] == "Algorithms in Python"

    # 3. Update
    update_book(b_id, 501, "Algorithms in Python 2nd Ed", "Guido van Rossum", "Algorithms", 2024, "978-1111111111", "Issued", db_path=temp_db)
    updated = get_book_by_id(b_id, db_path=temp_db)
    assert updated['title'] == "Algorithms in Python 2nd Ed"
    assert updated['status'] == "Issued"

    # 4. Delete
    delete_book(b_id, db_path=temp_db)
    assert get_book_by_id(b_id, db_path=temp_db) is None

def test_duplicate_book_id_prevented(temp_db):
    create_book(777, "Book One", "Author One", "CS", 2020, "978-123", db_path=temp_db)
    with pytest.raises(sqlite3.IntegrityError):
        create_book(777, "Book Two", "Author Two", "CS", 2021, "978-456", db_path=temp_db)

def test_dashboard_stats(temp_db):
    create_book(1, "B1", "A1", "AI", 2020, "111", "Available", db_path=temp_db)
    create_book(2, "B2", "A2", "AI", 2021, "222", "Issued", db_path=temp_db)
    stats = get_dashboard_stats(db_path=temp_db)
    assert stats['total_books'] == 2
    assert stats['available_books'] == 1
    assert stats['issued_books'] == 1
    assert stats['total_authors'] == 2
