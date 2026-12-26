# Algorithms package initialization
from .searching import linear_search, binary_search, is_sorted_by, normalize_value
from .sorting import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    execute_sort,
    SORTING_ALGORITHMS
)
from .benchmarking import benchmark_searching, benchmark_sorting, generate_synthetic_books
