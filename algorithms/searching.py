import time
from typing import List, Dict, Any, Tuple

def normalize_value(val: Any) -> Any:
    """Normalize values for robust comparisons (case-insensitive for strings, int for numeric)."""
    if val is None:
        return ""
    if isinstance(val, (int, float)):
        return val
    s = str(val).strip()
    # If it looks like an integer (e.g. book_id or year as string), convert to int for numeric ordering
    if s.isdigit():
        return int(s)
    return s.lower()

def is_sorted_by(data: List[Dict[str, Any]], field: str) -> bool:
    """Check if the dataset is already sorted in ascending order by the given field."""
    if len(data) <= 1:
        return True
    for i in range(len(data) - 1):
        v1 = normalize_value(data[i].get(field))
        v2 = normalize_value(data[i + 1].get(field))
        # Ensure compatible types for comparison
        if type(v1) != type(v2):
            v1, v2 = str(v1), str(v2)
        if v1 > v2:
            return False
    return True

def linear_search(data: List[Dict[str, Any]], field: str, target: Any, match_mode: str = 'contains', first_match_only: bool = False) -> Dict[str, Any]:
    """
    Execute Linear Search on the provided dataset.
    
    Parameters:
    - data: List of book dictionaries
    - field: Field name ('book_id', 'title', 'author', 'year', 'category', 'isbn')
    - target: Search query value
    - match_mode: 'exact' or 'contains' (prefix/substring)
    - first_match_only: If True, halts upon encountering first match. If False, scans entire collection to identify duplicate matches.
    
    Returns structured results including metrics and step-by-step execution trace.
    """
    start_time = time.perf_counter_ns()
    
    comparisons = 0
    found_indices = []
    found_books = []
    steps = []
    
    norm_target = normalize_value(target)
    
    for idx, item in enumerate(data):
        comparisons += 1
        item_val = item.get(field)
        norm_item = normalize_value(item_val)
        
        matched = False
        if match_mode == 'exact' or isinstance(norm_target, (int, float)):
            # Numeric fields like book_id or year use exact comparison
            if type(norm_target) != type(norm_item):
                matched = (str(norm_target) == str(norm_item))
            else:
                matched = (norm_target == norm_item)
        else:
            # String prefix/substring search
            matched = str(norm_target) in str(norm_item)
            
        step_entry = {
            "step_number": comparisons,
            "index": idx,
            "book_id": item.get('book_id'),
            "title": item.get('title'),
            "current_value": str(item_val),
            "target": str(target),
            "matched": matched,
            "explanation": f"Inspected index {idx} ('{item_val}'). {'Match found!' if matched else 'Did not match target.'}"
        }
        steps.append(step_entry)
        
        if matched:
            found_indices.append(idx)
            found_books.append(item)
            if first_match_only:
                break
            
    elapsed_ns = time.perf_counter_ns() - start_time
    elapsed_us = elapsed_ns / 1_000.0
    elapsed_ms = elapsed_ns / 1_000_000.0
    
    return {
        "algorithm": "Linear Search",
        "field": field,
        "target": target,
        "match_mode": match_mode,
        "total_items": len(data),
        "comparisons": comparisons,
        "execution_time_ns": elapsed_ns,
        "execution_time_us": round(elapsed_us, 2),
        "execution_time_ms": round(elapsed_ms, 4),
        "found_count": len(found_indices),
        "found_indices": found_indices,
        "found_books": found_books,
        "steps": steps,
        "summary": f"Linear Search scanned {comparisons}/{len(data)} items and found {len(found_books)} matching record(s)."
    }

def binary_search(data: List[Dict[str, Any]], field: str, target: Any, auto_sort: bool = True) -> Dict[str, Any]:
    """
    Execute Binary Search on the dataset.
    
    Binary Search requires the data to be ordered by the search field.
    If not already sorted and auto_sort is True, the dataset is sorted prior to search.
    
    Handles duplicates: Once a match is located at `mid`, expands left and right
    to collect all identical matches in the sorted collection.
    """
    # Verify if input is sorted
    initially_sorted = is_sorted_by(data, field)
    working_data = list(data)
    
    if not initially_sorted and auto_sort:
        # Sort using Python's stable sort key for preprocessing (as DAA requires sorted input for Binary Search)
        working_data = sorted(working_data, key=lambda b: (0 if normalize_value(b.get(field)) is None else 1, normalize_value(b.get(field))))
    
    start_time = time.perf_counter_ns()
    
    comparisons = 0
    steps = []
    found_indices = []
    found_books = []
    
    norm_target = normalize_value(target)
    
    low = 0
    high = len(working_data) - 1
    match_mid = -1
    
    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        mid_item = working_data[mid]
        mid_val = mid_item.get(field)
        norm_mid = normalize_value(mid_val)
        
        # Ensure type compatibility for comparison
        c_target = norm_target
        c_mid = norm_mid
        if type(c_target) != type(c_mid):
            c_target, c_mid = str(c_target), str(c_mid)
            
        step_record = {
            "step_number": comparisons,
            "low": low,
            "high": high,
            "mid": mid,
            "mid_book_id": mid_item.get('book_id'),
            "mid_title": mid_item.get('title'),
            "mid_value": str(mid_val),
            "target": str(target)
        }
        
        if c_mid == c_target:
            step_record["relation"] = "equal"
            step_record["eliminated_range"] = []
            step_record["explanation"] = f"Target matches midpoint element at index {mid} ('{mid_val}'). Match confirmed!"
            steps.append(step_record)
            match_mid = mid
            break
        elif c_mid < c_target:
            step_record["relation"] = "greater_than_mid"
            step_record["eliminated_range"] = [low, mid]
            step_record["explanation"] = f"Midpoint value '{mid_val}' < target '{target}'. Target must lie in upper half. Discarding indices [{low}..{mid}]."
            steps.append(step_record)
            low = mid + 1
        else:
            step_record["relation"] = "less_than_mid"
            step_record["eliminated_range"] = [mid, high]
            step_record["explanation"] = f"Midpoint value '{mid_val}' > target '{target}'. Target must lie in lower half. Discarding indices [{mid}..{high}]."
            steps.append(step_record)
            high = mid - 1
            
    # If found, check for duplicate keys adjacent to mid
    if match_mid != -1:
        # Scan left
        l_scan = match_mid
        while l_scan >= 0:
            val = normalize_value(working_data[l_scan].get(field))
            if (val == norm_target) or (str(val) == str(norm_target)):
                l_scan -= 1
            else:
                break
        left_bound = l_scan + 1
        
        # Scan right
        r_scan = match_mid
        while r_scan < len(working_data):
            val = normalize_value(working_data[r_scan].get(field))
            if (val == norm_target) or (str(val) == str(norm_target)):
                r_scan += 1
            else:
                break
        right_bound = r_scan - 1
        
        for k in range(left_bound, right_bound + 1):
            found_indices.append(k)
            found_books.append(working_data[k])
            
    elapsed_ns = time.perf_counter_ns() - start_time
    elapsed_us = elapsed_ns / 1_000.0
    elapsed_ms = elapsed_ns / 1_000_000.0
    
    return {
        "algorithm": "Binary Search",
        "field": field,
        "target": target,
        "was_originally_sorted": initially_sorted,
        "auto_sorted_applied": (not initially_sorted and auto_sort),
        "total_items": len(working_data),
        "comparisons": comparisons,
        "execution_time_ns": elapsed_ns,
        "execution_time_us": round(elapsed_us, 2),
        "execution_time_ms": round(elapsed_ms, 4),
        "found_count": len(found_indices),
        "found_indices": found_indices,
        "found_books": found_books,
        "sorted_data": working_data,
        "steps": steps,
        "summary": f"Binary Search completed in {comparisons} comparison(s) across {len(working_data)} sorted items. Found {len(found_books)} match(es)."
    }
