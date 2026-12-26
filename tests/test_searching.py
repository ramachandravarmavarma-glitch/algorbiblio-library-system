import pytest
from algorithms.searching import linear_search, binary_search, is_sorted_by, normalize_value

SAMPLE_DATA = [
    {"book_id": 101, "title": "Algorithms", "author": "Cormen"},
    {"book_id": 105, "title": "Clean Code", "author": "Martin"},
    {"book_id": 110, "title": "Deep Learning", "author": "Goodfellow"},
    {"book_id": 115, "title": "Design Patterns", "author": "Gamma"},
    {"book_id": 120, "title": "Operating Systems", "author": "Silberschatz"}
]

def test_linear_search_found():
    # Early exit on first match
    res_early = linear_search(SAMPLE_DATA, 'book_id', 110, match_mode='exact', first_match_only=True)
    assert res_early['found_count'] == 1
    assert res_early['found_books'][0]['title'] == "Deep Learning"
    assert res_early['comparisons'] == 3

    # Full scan for duplicates
    res_all = linear_search(SAMPLE_DATA, 'book_id', 110, match_mode='exact', first_match_only=False)
    assert res_all['found_count'] == 1
    assert res_all['comparisons'] == len(SAMPLE_DATA)

def test_linear_search_missing():
    res = linear_search(SAMPLE_DATA, 'book_id', 999, match_mode='exact')
    assert res['found_count'] == 0
    assert len(res['found_books']) == 0
    assert res['comparisons'] == len(SAMPLE_DATA)

def test_linear_search_empty():
    res = linear_search([], 'book_id', 100)
    assert res['found_count'] == 0
    assert res['comparisons'] == 0

def test_binary_search_found():
    res = binary_search(SAMPLE_DATA, 'book_id', 110)
    assert res['found_count'] >= 1
    assert res['found_books'][0]['title'] == "Deep Learning"
    assert res['comparisons'] <= 3

def test_binary_search_missing():
    res = binary_search(SAMPLE_DATA, 'book_id', 999)
    assert res['found_count'] == 0
    assert len(res['found_books']) == 0

def test_binary_search_empty():
    res = binary_search([], 'book_id', 100)
    assert res['found_count'] == 0
    assert res['comparisons'] == 0

def test_binary_search_duplicates():
    dup_data = [
        {"book_id": 10, "author": "Knuth"},
        {"book_id": 20, "author": "Knuth"},
        {"book_id": 30, "author": "Knuth"},
        {"book_id": 40, "author": "Turing"}
    ]
    res = binary_search(dup_data, 'author', 'Knuth')
    assert res['found_count'] == 3
    assert len(res['found_books']) == 3

def test_is_sorted_by():
    assert is_sorted_by(SAMPLE_DATA, 'book_id') is True
    unsorted = [SAMPLE_DATA[2], SAMPLE_DATA[0]]
    assert is_sorted_by(unsorted, 'book_id') is False
