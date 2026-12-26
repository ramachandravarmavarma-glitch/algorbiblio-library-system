import time
import random
from typing import List, Dict, Any
from .searching import linear_search, binary_search
from .sorting import bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort

def generate_synthetic_books(n: int, seed: int = 42) -> List[Dict[str, Any]]:
    """
    Generate reproducible, synthetic book records for benchmarking.
    Seed is fixed by default to guarantee identical datasets across algorithm comparisons.
    """
    rng = random.Random(seed)
    
    first_words = ["Advanced", "Foundations of", "Principles of", "Modern", "Essential", "Introduction to", "Handbook of", "Mastering", "The Art of", "Guide to"]
    subject_words = ["Algorithms", "Machine Learning", "Data Structures", "Quantum Computing", "Deep Networks", "Distributed Systems", "Cloud Computing", "Cyber Security", "Operating Systems", "Computer Vision"]
    last_words = ["in Practice", "for Engineers", "and Applications", "Design Patterns", "Volume 1", "Comprehensive Edition", "Cookbook", "Explained", "Architecture"]
    
    authors = [
        "Alan Turing", "Ada Lovelace", "Donald Knuth", "Grace Hopper", "Claude Shannon",
        "Leslie Lamport", "Barbara Liskov", "Edsger Dijkstra", "Tim Berners-Lee", "Ken Thompson",
        "Dennis Ritchie", "Bjarne Stroustrup", "Guido van Rossum", "Linus Torvalds", "John von Neumann"
    ]
    
    categories = ["Algorithms", "AI & ML", "Systems", "Security", "Databases", "Software Engineering"]
    
    books = []
    # Generate unique book IDs shuffled
    book_ids = list(range(1001, 1001 + n))
    rng.shuffle(book_ids)
    
    for i in range(n):
        title = f"{rng.choice(first_words)} {rng.choice(subject_words)} {rng.choice(last_words)}"
        author = rng.choice(authors)
        cat = rng.choice(categories)
        yr = rng.randint(1995, 2026)
        isbn = f"978-{rng.randint(10, 99)}-{rng.randint(1000, 9999)}-{rng.randint(100, 999)}-{rng.randint(0, 9)}"
        status = "Available" if rng.random() > 0.3 else "Issued"
        
        books.append({
            "id": i + 1,
            "book_id": book_ids[i],
            "title": title,
            "author": author,
            "category": cat,
            "year": yr,
            "isbn": isbn,
            "status": status
        })
        
    return books

def benchmark_searching(sizes: List[int] = None) -> Dict[str, Any]:
    """
    Run empirical benchmarks for Linear Search vs Binary Search across varied dataset sizes.
    Evaluates:
      - Best-case (first element)
      - Average-case (random existing element)
      - Worst-case (non-existent element)
    """
    if sizes is None:
        sizes = [100, 500, 1000, 2000]
        
    results = {
        "sizes": sizes,
        "linear_search": {
            "best_case_time_us": [],
            "avg_case_time_us": [],
            "worst_case_time_us": [],
            "avg_comparisons": [],
            "worst_comparisons": []
        },
        "binary_search": {
            "best_case_time_us": [],
            "avg_case_time_us": [],
            "worst_case_time_us": [],
            "avg_comparisons": [],
            "worst_comparisons": []
        }
    }
    
    for n in sizes:
        dataset = generate_synthetic_books(n, seed=100 + n)
        # Pre-sort for binary search as required
        sorted_dataset = sorted(dataset, key=lambda b: b['book_id'])
        
        # Test targets
        best_target = sorted_dataset[0]['book_id']
        avg_target = sorted_dataset[n // 2]['book_id']
        worst_target = 9999999 # guaranteed absent
        
        # Linear Search Benchmark (average over 5 runs for precision)
        # Avg Case
        ls_avg_times = []
        ls_avg_comps = []
        for _ in range(5):
            res = linear_search(dataset, 'book_id', avg_target, match_mode='exact')
            ls_avg_times.append(res['execution_time_us'])
            ls_avg_comps.append(res['comparisons'])
            
        # Best Case
        ls_best_res = linear_search(dataset, 'book_id', dataset[0]['book_id'], match_mode='exact')
        # Worst Case
        ls_worst_res = linear_search(dataset, 'book_id', worst_target, match_mode='exact')
        
        results["linear_search"]["best_case_time_us"].append(round(ls_best_res['execution_time_us'], 2))
        results["linear_search"]["avg_case_time_us"].append(round(sum(ls_avg_times) / len(ls_avg_times), 2))
        results["linear_search"]["worst_case_time_us"].append(round(ls_worst_res['execution_time_us'], 2))
        results["linear_search"]["avg_comparisons"].append(int(sum(ls_avg_comps) / len(ls_avg_comps)))
        results["linear_search"]["worst_comparisons"].append(ls_worst_res['comparisons'])
        
        # Binary Search Benchmark (average over 5 runs)
        bs_mid_idx = (len(sorted_dataset) - 1) // 2
        bs_best_target = sorted_dataset[bs_mid_idx]['book_id'] # Root midpoint is best case (1 comparison)
        bs_best_res = binary_search(sorted_dataset, 'book_id', bs_best_target, auto_sort=False)
        
        bs_avg_times = []
        bs_avg_comps = []
        for _ in range(5):
            res = binary_search(sorted_dataset, 'book_id', avg_target, auto_sort=False)
            bs_avg_times.append(res['execution_time_us'])
            bs_avg_comps.append(res['comparisons'])
            
        bs_worst_res = binary_search(sorted_dataset, 'book_id', worst_target, auto_sort=False)
        
        results["binary_search"]["best_case_time_us"].append(round(bs_best_res['execution_time_us'], 2))
        results["binary_search"]["avg_case_time_us"].append(round(sum(bs_avg_times) / len(bs_avg_times), 2))
        results["binary_search"]["worst_case_time_us"].append(round(bs_worst_res['execution_time_us'], 2))
        results["binary_search"]["avg_comparisons"].append(int(sum(bs_avg_comps) / len(bs_avg_comps)))
        results["binary_search"]["worst_comparisons"].append(bs_worst_res['comparisons'])
        
    return results

def benchmark_sorting(sizes: List[int] = None) -> Dict[str, Any]:
    """
    Run empirical benchmarks comparing Bubble, Selection, Insertion, Merge, and Quick Sort
    on identical random datasets.
    """
    if sizes is None:
        sizes = [100, 500, 1000, 2000]
        
    algorithms = [
        ("Bubble Sort", bubble_sort),
        ("Selection Sort", selection_sort),
        ("Insertion Sort", insertion_sort),
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort)
    ]
    
    results = {
        "sizes": sizes,
        "algorithms": {}
    }
    
    for name, _ in algorithms:
        results["algorithms"][name] = {
            "time_ms": [],
            "comparisons": [],
            "swaps_or_movements": []
        }
        
    for n in sizes:
        base_dataset = generate_synthetic_books(n, seed=500 + n)
        
        for name, fn in algorithms:
            # For O(n^2) algorithms, if n is large (> 2500), we can skip or cap
            res = fn(base_dataset, field='book_id', reverse=False, record_steps=False)
            results["algorithms"][name]["time_ms"].append(res["execution_time_ms"])
            results["algorithms"][name]["comparisons"].append(res["comparisons"])
            results["algorithms"][name]["swaps_or_movements"].append(res.get("swaps", 0) + res.get("movements", 0))
            
    return results
