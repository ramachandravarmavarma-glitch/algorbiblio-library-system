import os
import sqlite3
from datetime import datetime

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'library.db')

def get_db_connection(db_path=None):
    """Establish and return a connection to the SQLite database with Row factory."""
    path = db_path or DEFAULT_DB_PATH
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db(db_path=None):
    """Initialize the database using schema.sql."""
    schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
    with open(schema_path, 'r', encoding='utf-8') as f:
        schema_sql = f.read()

    conn = get_db_connection(db_path)
    try:
        with conn:
            conn.executescript(schema_sql)
    finally:
        conn.close()

def log_activity(action, details, db_path=None):
    """Log an activity event into the database."""
    conn = get_db_connection(db_path)
    try:
        with conn:
            conn.execute(
                "INSERT INTO activity_logs (action, details, timestamp) VALUES (?, ?, ?)",
                (action, details, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
            )
    finally:
        conn.close()

def get_recent_activities(limit=10, db_path=None):
    """Retrieve the most recent activity logs."""
    conn = get_db_connection(db_path)
    try:
        cur = conn.execute(
            "SELECT id, action, details, timestamp FROM activity_logs ORDER BY id DESC LIMIT ?",
            (limit,)
        )
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()

def get_all_books(db_path=None, category=None, search=None, sort_by=None, order='asc'):
    """Fetch all books with optional category filtering, text search, and order."""
    conn = get_db_connection(db_path)
    try:
        query = "SELECT * FROM books WHERE 1=1"
        params = []

        if category and category != 'All':
            query += " AND category = ?"
            params.append(category)

        if search:
            search_param = f"%{search.strip()}%"
            query += " AND (CAST(book_id AS TEXT) LIKE ? OR title LIKE ? OR author LIKE ? OR isbn LIKE ?)"
            params.extend([search_param, search_param, search_param, search_param])

        allowed_sort_fields = {
            'id': 'id',
            'book_id': 'book_id',
            'title': 'title',
            'author': 'author',
            'category': 'category',
            'year': 'year',
            'status': 'status'
        }
        sort_col = allowed_sort_fields.get(sort_by, 'book_id')
        sort_order = 'DESC' if str(order).lower() == 'desc' else 'ASC'
        query += f" ORDER BY {sort_col} {sort_order}"

        cur = conn.execute(query, params)
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()

def get_book_by_id(id_val, db_path=None):
    """Fetch a single book by database primary key or book_id."""
    conn = get_db_connection(db_path)
    try:
        cur = conn.execute("SELECT * FROM books WHERE id = ? OR book_id = ?", (id_val, id_val))
        row = cur.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()

def create_book(book_id, title, author, category, year, isbn, status='Available', db_path=None):
    """Insert a new book record with validation."""
    conn = get_db_connection(db_path)
    try:
        with conn:
            cur = conn.execute(
                """INSERT INTO books (book_id, title, author, category, year, isbn, status, created_at, updated_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'), datetime('now'))""",
                (int(book_id), title.strip(), author.strip(), category.strip(), int(year), isbn.strip(), status)
            )
            inserted_id = cur.lastrowid
        log_activity('ADD_BOOK', f"Added '{title.strip()}' (ID: {book_id}) by {author.strip()}", db_path=db_path)
        return inserted_id
    finally:
        conn.close()

def update_book(id_val, book_id, title, author, category, year, isbn, status, db_path=None):
    """Update an existing book record."""
    conn = get_db_connection(db_path)
    try:
        with conn:
            conn.execute(
                """UPDATE books 
                   SET book_id = ?, title = ?, author = ?, category = ?, year = ?, isbn = ?, status = ?, updated_at = datetime('now')
                   WHERE id = ?""",
                (int(book_id), title.strip(), author.strip(), category.strip(), int(year), isbn.strip(), status, id_val)
            )
        log_activity('UPDATE_BOOK', f"Updated book ID {book_id}: '{title.strip()}'", db_path=db_path)
        return True
    finally:
        conn.close()

def delete_book(id_val, db_path=None):
    """Delete a book record by primary key."""
    conn = get_db_connection(db_path)
    try:
        book = get_book_by_id(id_val, db_path)
        with conn:
            conn.execute("DELETE FROM books WHERE id = ?", (id_val,))
        if book:
            log_activity('DELETE_BOOK', f"Deleted '{book['title']}' (ID: {book['book_id']})", db_path=db_path)
        return True
    finally:
        conn.close()

def get_dashboard_stats(db_path=None):
    """Calculate summary statistics for dashboard display."""
    conn = get_db_connection(db_path)
    try:
        total_books = conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]
        available_books = conn.execute("SELECT COUNT(*) FROM books WHERE status = 'Available'").fetchone()[0]
        issued_books = conn.execute("SELECT COUNT(*) FROM books WHERE status = 'Issued'").fetchone()[0]
        total_authors = conn.execute("SELECT COUNT(DISTINCT author) FROM books").fetchone()[0]

        # Category distribution
        cur = conn.execute("SELECT category, COUNT(*) as count FROM books GROUP BY category ORDER BY count DESC")
        categories = {row['category']: row['count'] for row in cur.fetchall()}

        # Recently added books
        cur = conn.execute("SELECT * FROM books ORDER BY created_at DESC, id DESC LIMIT 5")
        recently_added = [dict(r) for r in cur.fetchall()]

        # Recently updated books
        cur = conn.execute("SELECT * FROM books ORDER BY updated_at DESC, id DESC LIMIT 5")
        recently_updated = [dict(r) for r in cur.fetchall()]

        return {
            'total_books': total_books,
            'available_books': available_books,
            'issued_books': issued_books,
            'total_authors': total_authors,
            'categories': categories,
            'recently_added': recently_added,
            'recently_updated': recently_updated
        }
    finally:
        conn.close()

def reset_db(db_path=None):
    """Drop and recreate tables."""
    conn = get_db_connection(db_path)
    try:
        with conn:
            conn.execute("DROP TABLE IF EXISTS activity_logs")
            conn.execute("DROP TABLE IF EXISTS books")
    finally:
        conn.close()
    init_db(db_path)
