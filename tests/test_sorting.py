import pytest
from algorithms.sorting import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    SORTING_ALGORITHMS
)

TEST_DATASETS = [
    # Random unsorted
    [{"book_id": 42}, {"book_id": 12}, {"book_id": 89}, {"book_id": 27}, {"book_id": 5}],
    # Already sorted
    [{"book_id": 5}, {"book_id": 12}, {"book_id": 27}, {"book_id": 42}, {"book_id": 89}],
    # Reverse sorted
    [{"book_id": 89}, {"book_id": 42}, {"book_id": 27}, {"book_id": 12}, {"book_id": 5}],
    # Duplicates
    [{"book_id": 10}, {"book_id": 20}, {"book_id": 10}, {"book_id": 30}, {"book_id": 20}],
    # Negative values
    [{"book_id": -5}, {"book_id": 15}, {"book_id": -20}, {"book_id": 0}, {"book_id": 8}],
    # Single element
    [{"book_id": 99}],
    # Empty
    []
]

@pytest.mark.parametrize("alg_name,alg_func", list(SORTING_ALGORITHMS.items()))
@pytest.mark.parametrize("dataset", TEST_DATASETS)
def test_all_sorting_algorithms_ascending(alg_name, alg_func, dataset):
    result = alg_func(dataset, field='book_id', reverse=False)
    actual_ids = [x['book_id'] for x in result['sorted_data']]
    expected_ids = sorted([x['book_id'] for x in dataset])
    assert actual_ids == expected_ids, f"{alg_name} failed ascending sort for dataset: {dataset}"

@pytest.mark.parametrize("alg_name,alg_func", list(SORTING_ALGORITHMS.items()))
@pytest.mark.parametrize("dataset", TEST_DATASETS)
def test_all_sorting_algorithms_descending(alg_name, alg_func, dataset):
    result = alg_func(dataset, field='book_id', reverse=True)
    actual_ids = [x['book_id'] for x in result['sorted_data']]
    expected_ids = sorted([x['book_id'] for x in dataset], reverse=True)
    assert actual_ids == expected_ids, f"{alg_name} failed descending sort for dataset: {dataset}"

def test_optimized_bubble_sort_already_sorted():
    already_sorted = [{"book_id": i} for i in range(10)]
    res = bubble_sort(already_sorted, field='book_id')
    # Optimized bubble sort should exit after 1 pass (9 comparisons)
    assert res['comparisons'] == 9
    assert res['swaps'] == 0
