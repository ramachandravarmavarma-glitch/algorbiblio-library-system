# College Microproject Report: Library Book Searching and Sorting System

**Subject:** Design and Analysis of Algorithms (DAA)  
**Course Code:** NYAI501  
**Academic Year:** 2026–2027, Odd Semester  
**Institution:** Sandip University, School of Computer Sciences and Engineering  
**Department:** Department of Artificial Intelligence and Machine Learning  
**Division:** D  
**Group Number:** 5  

### Project Team Members:
1. **S. V. P. K. H. Rama Chandra Varma**
2. **S. SHASHU**
3. **A. PRANIL**
4. **N. SAI MOHAN REDDY**

---

## 1. Title Page Information

- **Project Title:** Library Book Searching and Sorting System (AlgorBiblio)
- **Domain:** Data Structures, Algorithmic Analysis, and Web Systems
- **Platform:** Windows 11 / Cross-Platform Web Architecture
- **Technologies:** Python 3.12+, Flask 3.1, SQLite 3, Bootstrap 5, Chart.js 4.4, Playwright, python-pptx

---

## 2. Abstract

The **Library Book Searching and Sorting System** is an end-to-end full-stack software application and educational laboratory developed for the *Design and Analysis of Algorithms (DAA)* course. The system combines real persistent database management (CRUD operations on academic book records) with live, interactive algorithmic dissection. 

Users can manage physical and digital library inventory while visualizing the step-by-step mechanics of **Linear Search**, **Binary Search**, and five fundamental sorting algorithms: **Bubble Sort** (optimized), **Selection Sort**, **Insertion Sort**, **Merge Sort**, and **Quick Sort** (median-of-three). The system includes an automated empirical benchmarking engine measuring nanosecond-precision CPU times across reproducible synthetic datasets ($n \in \{100, 500, 1000, 2000\}$), bridging the gap between abstract asymptotic $\mathcal{O}$-notation and real hardware execution. All tests are validated via a 91-test suite, and genuine application screenshots are embedded into a 13-slide PowerPoint presentation.

---

## 3. Introduction

University libraries manage thousands to millions of volumes. The speed and reliability with which students, faculty, and automated systems can locate and organize catalog entries directly dictates organizational throughput. In computer science, searching and sorting represent the cornerstone algorithms of computational complexity. 

This project demonstrates how algorithms operate not as academic abstractions, but as the computational engine powering database indices, user search bars, and inventory organization. The project couples a modern dark navy and cyan UI with rigorous algorithmic implementations.

---

## 4. Problem Statement

1. **Scalability Bottlenecks:** Unindexed collections rely on sequential scanning, which exhibits $\mathcal{O}(n)$ degradation as the repository grows.
2. **Inventory Inconsistency:** Manual recordkeeping leads to missing fields, lost books, and unvalidated duplicate identifiers.
3. **Unsorted Inefficiencies:** Without sorting, advanced bisection algorithms like Binary Search cannot operate, forfeiting logarithmic $\mathcal{O}(\log n)$ search efficiency.
4. **Pedagogical Opacity:** Traditional software obscures algorithm mechanics, making it difficult for students to visualize range elimination, pivot selection, or element exchanges.

---

## 5. Objectives

- **Persistent CRUD Management:** Store book ID, title, author, category, publication year, ISBN, and availability status durably in SQLite.
- **Pure Algorithm Implementations:** Implement searching and sorting algorithms from scratch without utilizing language shortcuts such as `sorted()`.
- **Interactive Step Visualizers:** Render animations showing active comparisons, midpoints, eliminated ranges, and element swaps.
- **Empirical Benchmarking:** Collect wall-clock runtime ($\mu s$ and $ms$) and operation counts on identical reproducible datasets.
- **Automated Validation & Reporting:** Achieve 100% pass rates across test suites and automate documentation and presentation generation.

---

## 6. Existing System vs. Proposed System

| Feature | Existing Manual / Basic Systems | Proposed AlgorBiblio System |
|---|---|---|
| **Storage** | Physical registers or raw text files | Relational SQLite database with ACID guarantees |
| **Search Paradigm** | Sequential Linear Scan ($\mathcal{O}(n)$) | Multi-field Linear & Binary Search ($\mathcal{O}(\log n)$) |
| **Sorting** | Manual arrangement or uninspected built-ins | 5 custom algorithms with step telemetry |
| **Duplicate Handling** | Often causes errors or false negatives | Symmetric outward scans gather all duplicates |
| **Visualization** | None (black-box) | Animated arrays, cards, and range elimination |
| **Performance Measurement** | Anecdotal / Not tracked | Empirical nanosecond CPU timer & Chart.js graphs |

---

## 7. System Requirements

### Hardware Requirements
- **Processor:** Dual-core 2.0 GHz x86_64 or ARM64 processor (Intel Core i3/i5/i7/i9, AMD Ryzen, or Apple Silicon)
- **Memory (RAM):** 4 GB minimum (8 GB recommended for benchmark arrays)
- **Disk Storage:** 500 MB free storage for code, virtual environment, and database

### Software Requirements
- **Operating System:** Windows 11 / Windows 10, Linux (Ubuntu 22.04+), or macOS
- **Runtime:** Python 3.12+
- **Browser:** Google Chrome, Microsoft Edge, or Mozilla Firefox
- **Libraries:** Flask, python-pptx, Playwright, pytest, Chart.js

---

## 8. System Architecture

The application adopts a decoupled Model-View-Controller (MVC) architecture:

```
[ User Web Browser ]
        │  ▲
        │  │  HTTP / JSON API
        ▼  │
[ Flask Controller (app.py) ]
   ├── Routing & Parameter Validation
   ├── Activity Logger
   ├── Algorithmic Dispatcher
        │           │
        ▼           ▼
[ Algorithms Engine ]    [ SQLite Database (library.db) ]
  • searching.py           • books table
  • sorting.py             • activity_logs table
  • benchmarking.py        • schema.sql / db.py
```

### Request Flow
1. **User Interaction:** The user interacts with the Bootstrap/Custom CSS frontend.
2. **REST API Request:** Asynchronous `fetch()` calls send payloads to `/api/search`, `/api/sort`, or `/api/benchmark`.
3. **Execution & Instrumentation:** The backend algorithm runs, counting comparisons and recording step states.
4. **JSON Payload:** Metrics, step arrays, and sorted records return to the client.
5. **DOM Animation:** Frontend JS animates bars and cards based on the trace log.

---

## 9. Algorithm Explanations and Pseudocode

### 9.1 Linear Search
Scans elements sequentially from index 0 to $n-1$.
```text
Algorithm LinearSearch(A, n, target):
    comparisons = 0
    matches = []
    for i from 0 to n - 1:
        comparisons = comparisons + 1
        if A[i] == target:
            matches.append(i)
    return matches, comparisons
```

### 9.2 Binary Search
Requires $A$ to be sorted. Repeatedly halves the search interval.
```text
Algorithm BinarySearch(A, target):
    low = 0
    high = length(A) - 1
    while low <= high:
        mid = (low + high) // 2
        if A[mid] == target:
            # Expand left and right to gather all duplicates
            return collect_duplicates(A, mid)
        else if A[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return Not_Found
```

### 9.3 Bubble Sort (Optimized)
Passes through the array, swapping adjacent inverted elements. Terminated early if a pass yields 0 swaps.
```text
Algorithm BubbleSort(A, n):
    for i from 0 to n - 1:
        swapped = False
        for j from 0 to n - i - 2:
            if A[j] > A[j + 1]:
                swap(A[j], A[j + 1])
                swapped = True
        if not swapped:
            break
```

### 9.4 Selection Sort
Finds the minimum element from the unsorted suffix and exchanges it with the element at the beginning.
```text
Algorithm SelectionSort(A, n):
    for i from 0 to n - 1:
        min_idx = i
        for j from i + 1 to n - 1:
            if A[j] < A[min_idx]:
                min_idx = j
        if min_idx != i:
            swap(A[i], A[min_idx])
```

### 9.5 Insertion Sort
Maintains a sorted subarray and inserts each new element into its appropriate position.
```text
Algorithm InsertionSort(A, n):
    for i from 1 to n - 1:
        key = A[i]
        j = i - 1
        while j >= 0 and A[j] > key:
            A[j + 1] = A[j]
            j = j - 1
        A[j + 1] = key
```

### 9.6 Merge Sort
Divides the array into two halves, recursively sorts them, and merges the sorted halves.
```text
Algorithm MergeSort(A):
    if length(A) <= 1: return A
    mid = length(A) // 2
    left = MergeSort(A[0..mid])
    right = MergeSort(A[mid..end])
    return Merge(left, right)
```

### 9.7 Quick Sort (Median-of-Three)
Selects a pivot using the median of the first, middle, and last elements, partitions around the pivot, and recurses.
```text
Algorithm QuickSort(A, low, high):
    if low < high:
        pi = Partition(A, low, high)
        QuickSort(A, low, pi - 1)
        QuickSort(A, pi + 1, high)
```

---

## 10. Time and Space Complexity Analysis

| Algorithm | Paradigm | Best Time | Average Time | Worst Time | Auxiliary Space | Stable? |
|---|---|---|---|---|---|---|
| **Linear Search** | Sequential Scan | $\mathcal{O}(1)$ | $\mathcal{O}(n)$ | $\mathcal{O}(n)$ | $\mathcal{O}(1)$ | N/A |
| **Binary Search** | Decrease & Conquer | $\mathcal{O}(1)$ | $\mathcal{O}(\log n)$ | $\mathcal{O}(\log n)$ | $\mathcal{O}(1)$ (iterative) | N/A |
| **Bubble Sort** | Adjacent Exchange | $\mathcal{O}(n)$ (optimized) | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ | $\mathcal{O}(1)$ | Yes |
| **Selection Sort** | Greedy Minimum | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ | $\mathcal{O}(1)$ | No |
| **Insertion Sort** | Incremental Insertion | $\mathcal{O}(n)$ | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ | $\mathcal{O}(1)$ | Yes |
| **Merge Sort** | Divide & Conquer | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n)$ | Yes |
| **Quick Sort** | Divide & Conquer | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n^2)$ (degenerate) | $\mathcal{O}(\log n)$ | No |

---

## 11. Database Design

### Books Table Schema
```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id INTEGER UNIQUE NOT NULL,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    category TEXT NOT NULL,
    year INTEGER NOT NULL,
    isbn TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Available' CHECK(status IN ('Available', 'Issued')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Activity Logs Table Schema
```sql
CREATE TABLE activity_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    action TEXT NOT NULL,
    details TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 12. Implementation Details

- **Modular Organization:** Separated into `algorithms/`, `database/`, `templates/`, `static/`, and `tests/`.
- **String Normalization:** String comparisons utilize `.strip().lower()` to handle case discrepancies and spacing gracefully.
- **Timer Resolution:** Python's `time.perf_counter_ns()` provides sub-microsecond resolution for timing benchmarks.
- **Safety Safeguards:** For $n > 2000$, $\mathcal{O}(n^2)$ algorithms are handled safely to preserve browser responsiveness.

---

## 13. Testing Methodology and Verified Results

Testing was conducted using **pytest 9.1** across four suites:
- `test_searching.py`: Linear and Binary Search, empty inputs, missing keys, duplicate keys, and sorted verification.
- `test_sorting.py`: All 5 sorting algorithms tested against Python's `sorted()` ground truth on random, already-sorted, reverse-sorted, duplicates, negative numbers, and single-item inputs.
- `test_database.py`: CRUD operations, duplicate book ID constraint violation checks, and dashboard metrics.
- `test_routes.py`: Flask routes, response status codes, template rendering, and JSON API responses.

**Test Results Summary:**
- **Total Tests Run:** 91
- **Passed:** 91
- **Failed:** 0
- **Execution Duration:** 0.41 seconds

---

## 14. Screenshots of the Completed Application

All screenshots captured from the live application running on Windows 11 at 1440 × 900 resolution:

1. `01_dashboard.png`: Modern dark navy dashboard with aggregated metrics and charts.
2. `02_book_catalog.png`: Interactive catalog table with category filtering and sorting.
3. `03_add_book.png`: Validated book creation form with unique ID checking.
4. `04_search_lab.png`: Search laboratory initial state with algorithm configuration.
5. `05_binary_search_steps.png`: Binary search visualizer highlighting midpoints and discarded intervals.
6. `06_search_result.png`: Search result card showing matched records and metrics.
7. `07_sorting_lab.png`: Sorting laboratory displaying dynamic array bars.
8. `08_sorting_result.png`: Post-sorting array showing reordered bars and verification.
9. `09_complexity_analyzer.png`: Comprehensive asymptotic complexity matrix table.
10. `10_performance_analytics.png`: Chart.js benchmark graphs comparing empirical scaling.
11. `11_database_books.png`: Book management catalog demonstrating persisted SQLite records.
12. `12_about_team.png`: Academic metadata and group member profile cards.

---

## 15. Limitations

- **Local Concurrency:** SQLite is optimized for local/embedded workloads; enterprise multi-branch scaling requires PostgreSQL or MySQL.
- **In-Memory Sorting Visualizer:** Visual steps in the browser are capped at 150 frames to avoid DOM freezing.
- **User Authentication:** The current microproject operates with open local administrator access without multi-tenant role separation.

---

## 16. Future Scope

- **Role-Based Access Control (RBAC):** Separate user roles for Students, Faculty, and Head Librarians.
- **Hardware Integration:** Support barcode and RFID scanners for physical book issuance.
- **Cloud Database Migration:** Migration to hosted PostgreSQL with Redis caching for high-concurrency environments.
- **Advanced Data Structures:** Implementation of AVL Trees, B-Trees, and Tries for prefix-based autocompletion.

---

## 17. Conclusion

The **Library Book Searching and Sorting System** successfully meets all college microproject requirements for *Design and Analysis of Algorithms (NYAI501)*. By uniting a persistent SQLite backend with clean, uncompromised algorithm implementations and an interactive dark navy UI, the project provides both a practical management tool and an insightful educational visualizer.

---

## 18. References

1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). *Introduction to Algorithms* (3rd ed.). MIT Press.
2. Skiena, S. S. (2020). *The Algorithm Design Manual* (3rd ed.). Springer.
3. Knuth, D. E. (1998). *The Art of Computer Programming, Volume 3: Sorting and Searching* (2nd ed.). Addison-Wesley.
4. Grinberg, M. (2018). *Flask Web Development: Developing Web Applications with Python*. O'Reilly Media.
