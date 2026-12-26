import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_dashboard_route(client):
    res = client.get('/')
    assert res.status_code == 200
    assert b"Library Book Searching and Sorting System" in res.data

def test_books_catalog_route(client):
    res = client.get('/books')
    assert res.status_code == 200
    assert b"Book Catalog" in res.data

def test_search_lab_route(client):
    res = client.get('/search-lab')
    assert res.status_code == 200
    assert b"Searching Algorithm Laboratory" in res.data

def test_sorting_lab_route(client):
    res = client.get('/sorting-lab')
    assert res.status_code == 200
    assert b"Sorting Algorithm Laboratory" in res.data

def test_complexity_route(client):
    res = client.get('/complexity')
    assert res.status_code == 200
    assert b"Algorithm Complexity Analyzer" in res.data

def test_analytics_route(client):
    res = client.get('/analytics')
    assert res.status_code == 200
    assert b"Performance Benchmarking Suite" in res.data

def test_about_route(client):
    res = client.get('/about')
    assert res.status_code == 200
    assert b"Sandip University" in res.data
    assert b"Rama Chandra Varma" in res.data

def test_api_search_endpoint(client):
    res = client.post('/api/search', json={'algorithm': 'binary', 'field': 'book_id', 'target': '101'})
    assert res.status_code == 200
    data = res.get_json()
    assert 'algorithm' in data
    assert 'comparisons' in data

def test_api_sort_endpoint(client):
    res = client.post('/api/sort', json={'algorithm': 'quick', 'field': 'book_id', 'order': 'asc'})
    assert res.status_code == 200
    data = res.get_json()
    assert 'sorted_data' in data
    assert 'comparisons' in data
