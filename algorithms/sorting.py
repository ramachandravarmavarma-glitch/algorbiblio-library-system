import time
import copy
from typing import List, Dict, Any, Tuple, Callable

def extract_sort_key(item: Dict[str, Any], field: str) -> Any:
    """Extract and normalize comparison value for a given field."""
    val = item.get(field)
    if val is None:
        return ""
    if isinstance(val, (int, float)):
        return val
    s = str(val).strip()
    if s.isdigit():
        return int(s)
    return s.lower()

def compare_keys(val1: Any, val2: Any, reverse: bool = False) -> int:
    """
    Compare two values.
    Returns:
       < 0 if val1 < val2 (in standard order)
       == 0 if val1 == val2
       > 0 if val1 > val2
    Takes reverse into account if comparing for order correctness.
    """
    if type(val1) != type(val2):
        val1, val2 = str(val1), str(val2)
    
    if val1 < val2:
        return 1 if reverse else -1
    elif val1 > val2:
        return -1 if reverse else 1
    return 0

def bubble_sort(
    data: List[Dict[str, Any]],
    field: str = 'book_id',
    reverse: bool = False,
    record_steps: bool = False,
    max_steps: int = 150
) -> Dict[str, Any]:
    """
    Optimized Bubble Sort implementation.
    Includes early exit optimization if no swaps occur during a pass (achieving O(n) best-case).
    """
    arr = copy.deepcopy(data)
    n = len(arr)
    comparisons = 0
    swaps = 0
    steps = []
    
    start_time = time.perf_counter_ns()
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            comparisons += 1
            k1 = extract_sort_key(arr[j], field)
            k2 = extract_sort_key(arr[j + 1], field)
            
            should_swap = (compare_keys(k1, k2, reverse=reverse) > 0)
            
            if record_steps and len(steps) < max_steps:
                steps.append({
                    "step_number": len(steps) + 1,
                    "action": "compare",
                    "indices": [j, j + 1],
                    "values": [str(arr[j].get(field)), str(arr[j + 1].get(field))],
                    "swapped": should_swap,
                    "array_state": [x.get(field) for x in arr]
                })
                
            if should_swap:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
                
                if record_steps and len(steps) < max_steps:
                    steps.append({
                        "step_number": len(steps) + 1,
                        "action": "swap",
                        "indices": [j, j + 1],
                        "values": [str(arr[j].get(field)), str(arr[j + 1].get(field))],
                        "swapped": True,
                        "array_state": [x.get(field) for x in arr]
                    })
                    
        # Early-exit optimization
        if not swapped:
            break
            
    elapsed_ns = time.perf_counter_ns() - start_time
    elapsed_us = elapsed_ns / 1_000.0
    elapsed_ms = elapsed_ns / 1_000_000.0
    
    return {
        "algorithm": "Bubble Sort",
        "field": field,
        "order": "descending" if reverse else "ascending",
        "total_items": n,
        "comparisons": comparisons,
        "swaps": swaps,
        "movements": swaps * 3, # 3 element assignments per swap
        "execution_time_ns": elapsed_ns,
        "execution_time_us": round(elapsed_us, 2),
        "execution_time_ms": round(elapsed_ms, 4),
        "steps": steps,
        "sorted_data": arr
    }

def selection_sort(
    data: List[Dict[str, Any]],
    field: str = 'book_id',
    reverse: bool = False,
    record_steps: bool = False,
    max_steps: int = 150
) -> Dict[str, Any]:
    """
    Selection Sort implementation.
    Repeatedly finds minimum (or maximum) from the unsorted segment and moves it to beginning.
    """
    arr = copy.deepcopy(data)
    n = len(arr)
    comparisons = 0
    swaps = 0
    steps = []
    
    start_time = time.perf_counter_ns()
    
    for i in range(n):
        target_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            k_cur = extract_sort_key(arr[j], field)
            k_target = extract_sort_key(arr[target_idx], field)
            
            if compare_keys(k_cur, k_target, reverse=reverse) < 0:
                target_idx = j
                
            if record_steps and len(steps) < max_steps:
                steps.append({
                    "step_number": len(steps) + 1,
                    "action": "compare",
                    "indices": [target_idx, j],
                    "values": [str(arr[target_idx].get(field)), str(arr[j].get(field))],
                    "swapped": False,
                    "array_state": [x.get(field) for x in arr]
                })
                
        if target_idx != i:
            arr[i], arr[target_idx] = arr[target_idx], arr[i]
            swaps += 1
            if record_steps and len(steps) < max_steps:
                steps.append({
                    "step_number": len(steps) + 1,
                    "action": "swap",
                    "indices": [i, target_idx],
                    "values": [str(arr[i].get(field)), str(arr[target_idx].get(field))],
                    "swapped": True,
                    "array_state": [x.get(field) for x in arr]
                })
                
    elapsed_ns = time.perf_counter_ns() - start_time
    elapsed_us = elapsed_ns / 1_000.0
    elapsed_ms = elapsed_ns / 1_000_000.0
    
    return {
        "algorithm": "Selection Sort",
        "field": field,
        "order": "descending" if reverse else "ascending",
        "total_items": n,
        "comparisons": comparisons,
        "swaps": swaps,
        "movements": swaps * 3,
        "execution_time_ns": elapsed_ns,
        "execution_time_us": round(elapsed_us, 2),
        "execution_time_ms": round(elapsed_ms, 4),
        "steps": steps,
        "sorted_data": arr
    }

def insertion_sort(
    data: List[Dict[str, Any]],
    field: str = 'book_id',
    reverse: bool = False,
    record_steps: bool = False,
    max_steps: int = 150
) -> Dict[str, Any]:
    """
    Insertion Sort implementation.
    Iteratively inserts each element into its proper position in the sorted prefix.
    """
    arr = copy.deepcopy(data)
    n = len(arr)
    comparisons = 0
    movements = 0
    swaps = 0
    steps = []
    
    start_time = time.perf_counter_ns()
    
    for i in range(1, n):
        key_item = arr[i]
        key_val = extract_sort_key(key_item, field)
        j = i - 1
        
        while j >= 0:
            comparisons += 1
            cur_val = extract_sort_key(arr[j], field)
            
            if compare_keys(cur_val, key_val, reverse=reverse) > 0:
                arr[j + 1] = arr[j]
                movements += 1
                if record_steps and len(steps) < max_steps:
                    steps.append({
                        "step_number": len(steps) + 1,
                        "action": "shift",
                        "indices": [j, j + 1],
                        "values": [str(arr[j].get(field)), str(key_item.get(field))],
                        "array_state": [x.get(field) for x in arr]
                    })
                j -= 1
            else:
                break
                
        arr[j + 1] = key_item
        movements += 1
        if (j + 1) != i:
            swaps += 1
            
        if record_steps and len(steps) < max_steps:
            steps.append({
                "step_number": len(steps) + 1,
                "action": "insert",
                "indices": [i, j + 1],
                "values": [str(key_item.get(field))],
                "array_state": [x.get(field) for x in arr]
            })
            
    elapsed_ns = time.perf_counter_ns() - start_time
    elapsed_us = elapsed_ns / 1_000.0
    elapsed_ms = elapsed_ns / 1_000_000.0
    
    return {
        "algorithm": "Insertion Sort",
        "field": field,
        "order": "descending" if reverse else "ascending",
        "total_items": n,
        "comparisons": comparisons,
        "swaps": swaps,
        "movements": movements,
        "execution_time_ns": elapsed_ns,
        "execution_time_us": round(elapsed_us, 2),
        "execution_time_ms": round(elapsed_ms, 4),
        "steps": steps,
        "sorted_data": arr
    }

def merge_sort(
    data: List[Dict[str, Any]],
    field: str = 'book_id',
    reverse: bool = False,
    record_steps: bool = False,
    max_steps: int = 150
) -> Dict[str, Any]:
    """
    Merge Sort implementation.
    Classic recursive divide-and-conquer algorithm with linear auxiliary space merge.
    """
    arr = copy.deepcopy(data)
    comparisons = 0
    movements = 0
    steps = []
    
    start_time = time.perf_counter_ns()
    
    def _merge_sort_recursive(items: List[Dict[str, Any]], depth: int = 0) -> List[Dict[str, Any]]:
        nonlocal comparisons, movements
        if len(items) <= 1:
            return items
            
        mid = len(items) // 2
        left_sub = _merge_sort_recursive(items[:mid], depth + 1)
        right_sub = _merge_sort_recursive(items[mid:], depth + 1)
        
        # Merge operation
        merged = []
        i = j = 0
        while i < len(left_sub) and j < len(right_sub):
            comparisons += 1
            k1 = extract_sort_key(left_sub[i], field)
            k2 = extract_sort_key(right_sub[j], field)
            
            if compare_keys(k1, k2, reverse=reverse) <= 0:
                merged.append(left_sub[i])
                i += 1
            else:
                merged.append(right_sub[j])
                j += 1
            movements += 1
            
        while i < len(left_sub):
            merged.append(left_sub[i])
            i += 1
            movements += 1
            
        while j < len(right_sub):
            merged.append(right_sub[j])
            j += 1
            movements += 1
            
        if record_steps and len(steps) < max_steps:
            steps.append({
                "step_number": len(steps) + 1,
                "action": "merge",
                "depth": depth,
                "merged_size": len(merged),
                "sample_elements": [x.get(field) for x in merged[:8]]
            })
            
        return merged

    sorted_arr = _merge_sort_recursive(arr)
    
    elapsed_ns = time.perf_counter_ns() - start_time
    elapsed_us = elapsed_ns / 1_000.0
    elapsed_ms = elapsed_ns / 1_000_000.0
    
    return {
        "algorithm": "Merge Sort",
        "field": field,
        "order": "descending" if reverse else "ascending",
        "total_items": len(sorted_arr),
        "comparisons": comparisons,
        "swaps": 0, # Merge sort uses array movements rather than direct in-place swaps
        "movements": movements,
        "execution_time_ns": elapsed_ns,
        "execution_time_us": round(elapsed_us, 2),
        "execution_time_ms": round(elapsed_ms, 4),
        "steps": steps,
        "sorted_data": sorted_arr
    }

def quick_sort(
    data: List[Dict[str, Any]],
    field: str = 'book_id',
    reverse: bool = False,
    record_steps: bool = False,
    max_steps: int = 150
) -> Dict[str, Any]:
    """
    Quick Sort implementation.
    In-place divide-and-conquer sorting with median-of-three pivot selection.
    """
    arr = copy.deepcopy(data)
    comparisons = 0
    swaps = 0
    steps = []
    
    start_time = time.perf_counter_ns()
    
    def _median_of_three(low: int, high: int):
        nonlocal comparisons, swaps
        mid = (low + high) // 2
        k_low = extract_sort_key(arr[low], field)
        k_mid = extract_sort_key(arr[mid], field)
        k_high = extract_sort_key(arr[high], field)
        
        comparisons += 1
        if compare_keys(k_low, k_mid, reverse=reverse) > 0:
            arr[low], arr[mid] = arr[mid], arr[low]
            swaps += 1
            
        comparisons += 1
        if compare_keys(arr[low].get(field), arr[high].get(field), reverse=reverse) > 0:
            arr[low], arr[high] = arr[high], arr[low]
            swaps += 1
            
        comparisons += 1
        if compare_keys(arr[mid].get(field), arr[high].get(field), reverse=reverse) > 0:
            arr[mid], arr[high] = arr[high], arr[mid]
            swaps += 1
            
        # Place median pivot at high - 1
        arr[mid], arr[high - 1] = arr[high - 1], arr[mid]
        swaps += 1
        return arr[high - 1]

    def _partition(low: int, high: int) -> int:
        nonlocal comparisons, swaps
        # If small subarray, use simple rightmost pivot
        if (high - low) < 3:
            pivot = arr[high]
            p_val = extract_sort_key(pivot, field)
            i = low - 1
            for j in range(low, high):
                comparisons += 1
                cur_val = extract_sort_key(arr[j], field)
                if compare_keys(cur_val, p_val, reverse=reverse) <= 0:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
                    swaps += 1
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            swaps += 1
            return i + 1
        else:
            pivot = _median_of_three(low, high)
            p_val = extract_sort_key(pivot, field)
            i = low
            j = high - 1
            while True:
                i += 1
                while i < high and compare_keys(extract_sort_key(arr[i], field), p_val, reverse=reverse) < 0:
                    comparisons += 1
                    i += 1
                comparisons += 1
                
                j -= 1
                while j > low and compare_keys(extract_sort_key(arr[j], field), p_val, reverse=reverse) > 0:
                    comparisons += 1
                    j -= 1
                comparisons += 1
                
                if i >= j:
                    break
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
                
            arr[i], arr[high - 1] = arr[high - 1], arr[i]
            swaps += 1
            return i

    def _quick_sort_recursive(low: int, high: int):
        if low < high:
            pi = _partition(low, high)
            if record_steps and len(steps) < max_steps:
                steps.append({
                    "step_number": len(steps) + 1,
                    "action": "partition",
                    "pivot_index": pi,
                    "pivot_value": str(arr[pi].get(field)),
                    "low": low,
                    "high": high,
                    "array_state": [x.get(field) for x in arr]
                })
            _quick_sort_recursive(low, pi - 1)
            _quick_sort_recursive(pi + 1, high)

    if len(arr) > 1:
        _quick_sort_recursive(0, len(arr) - 1)
        
    elapsed_ns = time.perf_counter_ns() - start_time
    elapsed_us = elapsed_ns / 1_000.0
    elapsed_ms = elapsed_ns / 1_000_000.0
    
    return {
        "algorithm": "Quick Sort",
        "field": field,
        "order": "descending" if reverse else "ascending",
        "total_items": len(arr),
        "comparisons": comparisons,
        "swaps": swaps,
        "movements": swaps * 3,
        "execution_time_ns": elapsed_ns,
        "execution_time_us": round(elapsed_us, 2),
        "execution_time_ms": round(elapsed_ms, 4),
        "steps": steps,
        "sorted_data": arr
    }

SORTING_ALGORITHMS = {
    'bubble': bubble_sort,
    'selection': selection_sort,
    'insertion': insertion_sort,
    'merge': merge_sort,
    'quick': quick_sort
}

def execute_sort(algorithm_name: str, data: List[Dict[str, Any]], field: str = 'book_id', reverse: bool = False, record_steps: bool = False):
    """Dispatcher to execute a specific sorting algorithm by key name."""
    alg = SORTING_ALGORITHMS.get(algorithm_name.lower())
    if not alg:
        raise ValueError(f"Unknown sorting algorithm: '{algorithm_name}'. Available: {list(SORTING_ALGORITHMS.keys())}")
    return alg(data, field=field, reverse=reverse, record_steps=record_steps)
