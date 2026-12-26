import os
import sys
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify

# Ensure local packages can be imported
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.db import (
    init_db,
    get_all_books,
    get_book_by_id,
    create_book,
    update_book,
    delete_book,
    get_dashboard_stats,
    get_recent_activities,
    log_activity
)
from database.seed import seed_database
from algorithms.searching import linear_search, binary_search
from algorithms.sorting import execute_sort, SORTING_ALGORITHMS
from algorithms.benchmarking import benchmark_searching, benchmark_sorting

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'library_daa_microproject_secret_key_2026')

# Initialize DB on first load
with app.app_context():
    init_db()
    # Seed demonstration books if empty
    seed_database(force=False)

@app.route('/')
def dashboard():
    """Application Dashboard with system metrics and charts."""
    stats = get_dashboard_stats()
    recent_activities = get_recent_activities(limit=8)
    return render_template(
        'dashboard.html',
        stats=stats,
        recent_activities=recent_activities,
        active_page='dashboard'
    )

@app.route('/books')
def books():
    """Book catalog with search, category filtering, and sorting."""
    search_term = request.args.get('search', '').strip()
    category = request.args.get('category', 'All').strip()
    sort_by = request.args.get('sort_by', 'book_id')
    order = request.args.get('order', 'asc')

    book_list = get_all_books(category=category, search=search_term, sort_by=sort_by, order=order)
    
    # Get distinct categories for dropdown
    all_books_raw = get_all_books()
    distinct_categories = sorted(list(set(b['category'] for b in all_books_raw)))

    return render_template(
        'books.html',
        books=book_list,
        categories=distinct_categories,
        search_term=search_term,
        selected_category=category,
        sort_by=sort_by,
        order=order,
        active_page='books'
    )

@app.route('/books/add', methods=['GET', 'POST'])
def add_book():
    """Add a new book record with server-side validation."""
    if request.method == 'POST':
        book_id = request.form.get('book_id', '').strip()
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        category = request.form.get('category', '').strip()
        year = request.form.get('year', '').strip()
        isbn = request.form.get('isbn', '').strip()
        status = request.form.get('status', 'Available').strip()

        # Validation
        if not (book_id and title and author and category and year and isbn):
            flash('All fields are required.', 'error')
            return render_template('book_form.html', book=None, active_page='books')

        try:
            book_id_int = int(book_id)
            year_int = int(year)
        except ValueError:
            flash('Book ID and Year must be valid numeric values.', 'error')
            return render_template('book_form.html', book=None, active_page='books')

        # Check for duplicate book_id
        existing = get_book_by_id(book_id_int)
        if existing:
            flash(f'A book with ID {book_id_int} already exists in the repository.', 'error')
            return render_template('book_form.html', book=None, active_page='books')

        try:
            create_book(book_id_int, title, author, category, year_int, isbn, status)
            flash(f"Book '{title}' successfully added to repository.", 'success')
            return redirect(url_for('books'))
        except Exception as e:
            flash(f"Failed to add book: {str(e)}", 'error')
            return render_template('book_form.html', book=None, active_page='books')

    return render_template('book_form.html', book=None, active_page='books')

@app.route('/books/edit/<int:id>', methods=['GET', 'POST'])
def edit_book(id):
    """Edit an existing book record."""
    book = get_book_by_id(id)
    if not book:
        flash('Book record not found.', 'error')
        return redirect(url_for('books'))

    if request.method == 'POST':
        book_id = request.form.get('book_id', '').strip()
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        category = request.form.get('category', '').strip()
        year = request.form.get('year', '').strip()
        isbn = request.form.get('isbn', '').strip()
        status = request.form.get('status', 'Available').strip()

        try:
            book_id_int = int(book_id)
            year_int = int(year)
        except ValueError:
            flash('Book ID and Year must be numeric integers.', 'error')
            return render_template('book_form.html', book=book, active_page='books')

        # Check if another book uses this book_id
        existing = get_book_by_id(book_id_int)
        if existing and existing['id'] != id:
            flash(f'Book ID {book_id_int} is already assigned to another book.', 'error')
            return render_template('book_form.html', book=book, active_page='books')

        try:
            update_book(id, book_id_int, title, author, category, year_int, isbn, status)
            flash(f"Book '{title}' updated successfully.", 'success')
            return redirect(url_for('books'))
        except Exception as e:
            flash(f"Failed to update book: {str(e)}", 'error')
            return render_template('book_form.html', book=book, active_page='books')

    return render_template('book_form.html', book=book, active_page='books')

@app.route('/books/delete/<int:id>', methods=['POST'])
def delete_book_route(id):
    """Delete a book record from SQLite."""
    delete_book(id)
    flash('Book record removed from catalog.', 'info')
    return redirect(url_for('books'))

@app.route('/reseed', methods=['POST'])
def reseed_db_route():
    """Reseed the database with demonstration records."""
    seed_database(force=True)
    flash('Demonstration records successfully reseeded into the database.', 'success')
    return redirect(url_for('dashboard'))

@app.route('/search-lab')
def search_lab():
    """Interactive Searching Laboratory."""
    return render_template('search_lab.html', active_page='search_lab')

@app.route('/sorting-lab')
def sorting_lab():
    """Interactive Sorting Laboratory."""
    return render_template('sorting_lab.html', active_page='sorting_lab')

@app.route('/complexity')
def complexity():
    """Theoretical Complexity Analyzer."""
    return render_template('complexity.html', active_page='complexity')

@app.route('/analytics')
def analytics():
    """Empirical Benchmarking & Performance Analytics."""
    return render_template('analytics.html', active_page='analytics')

@app.route('/about')
def about():
    """About page with team details, institution, and project overview."""
    return render_template('about.html', active_page='about')

# ==================== JSON API Endpoints ====================

@app.route('/api/books')
def api_books():
    """Return all books as JSON for client visualizers."""
    books_list = get_all_books()
    return jsonify(books_list)

@app.route('/api/search', methods=['POST'])
def api_search():
    """Execute search algorithm on repository books."""
    payload = request.get_json() or {}
    alg = payload.get('algorithm', 'binary').lower()
    field = payload.get('field', 'book_id')
    target = payload.get('target', '')

    data = get_all_books()

    if alg == 'linear':
        res = linear_search(data, field=field, target=target, match_mode='contains')
    else:
        # Binary Search requires sorted data
        res = binary_search(data, field=field, target=target, auto_sort=True)

    log_activity('SEARCH_RUN', f"Ran {res['algorithm']} on field '{field}' for target '{target}'")
    return jsonify(res)

@app.route('/api/sort', methods=['POST'])
def api_sort():
    """Execute sorting algorithm on repository books."""
    payload = request.get_json() or {}
    alg = payload.get('algorithm', 'quick').lower()
    field = payload.get('field', 'book_id')
    order = payload.get('order', 'asc').lower()
    record_steps = payload.get('record_steps', True)

    data = get_all_books()
    reverse = (order == 'desc')

    try:
        res = execute_sort(alg, data, field=field, reverse=reverse, record_steps=record_steps)
        log_activity('SORT_RUN', f"Sorted {len(data)} books using {res['algorithm']} by '{field}' ({order})")
        return jsonify(res)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/benchmark/search')
def api_benchmark_search():
    """Run live searching benchmark."""
    results = benchmark_searching(sizes=[100, 500, 1000, 2000])
    return jsonify(results)

@app.route('/api/benchmark/sorting')
def api_benchmark_sorting():
    """Run live sorting benchmark."""
    results = benchmark_sorting(sizes=[100, 500, 1000, 2000])
    return jsonify(results)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"Starting Library Book Searching & Sorting System on http://127.0.0.1:{port}")
    app.run(host='127.0.0.1', port=port, debug=True)
