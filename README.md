# Library Book Searching and Sorting System (AlgorBiblio)

**Course:** Design and Analysis of Algorithms (DAA) • Course Code: `NYAI501`  
**Academic Year:** 2026–2027 (Odd Semester)  
**Institution:** Sandip University, School of Computer Sciences and Engineering  
**Department:** Department of Artificial Intelligence and Machine Learning  
**Division:** D | **Group Number:** 5  

### Project Team Members:
1. **S. V. P. K. H. Rama Chandra Varma**
2. **S. SHASHU**
3. **A. PRANIL**
4. **N. SAI MOHAN REDDY**

---

## 1. Project Overview

**AlgorBiblio** is a college microproject combining real database management with an interactive algorithmic visualization laboratory. Built using **Python 3.12+**, **Flask**, and **SQLite**, it provides full CRUD inventory management for academic library books and demonstrates the operational mechanics and computational complexity of:

- **Searching Algorithms:** Linear Search ($\mathcal{O}(n)$) and Binary Search ($\mathcal{O}(\log n)$) with step-by-step visual bisection and interval pruning.
- **Sorting Algorithms:** Bubble Sort (optimized with early flag), Selection Sort, Insertion Sort, Merge Sort (divide-and-conquer), and Quick Sort (median-of-three partition).
- **Complexity Analyzer:** Educational reference comparing theoretical time/space complexities and invariants.
- **Empirical Benchmarking Suite:** Measures real-world CPU runtimes ($\mu s$ and $ms$) and comparisons on reproducible datasets of 100, 500, 1,000, and 2,000 books with interactive Chart.js graphs.
- **13-Slide Editable PowerPoint:** Programmatically generated `.pptx` presentation containing genuine embedded screenshots captured from the running application.

---

## 2. Project Directory Structure

```
library_book_search_sort/
├── app.py                         # Central Flask application and API endpoints
├── capture_screenshots.py         # Automated Playwright screenshot capturer
├── requirements.txt               # Python package dependencies
├── run.bat                        # Windows 11 one-click launcher
├── generate_ppt.bat               # Presentation regeneration script
├── README.md                      # Comprehensive user & developer guide
├── .gitignore                     # Git ignore file
├── algorithms/
│   ├── __init__.py                # Package initialization
│   ├── searching.py               # Linear Search & Binary Search implementations
│   ├── sorting.py                 # Bubble, Selection, Insertion, Merge, Quick Sort
│   └── benchmarking.py            # Empirical benchmarking engine
├── database/
│   ├── __init__.py                # Database package initialization
│   ├── db.py                      # SQLite helper functions, CRUD operations
│   ├── schema.sql                 # SQL schema (books and activity_logs)
│   └── seed.py                    # Seeding script with 24 sample academic books
├── templates/
│   ├── base.html                  # Base layout with glassmorphism navbar & footer
│   ├── dashboard.html             # Summary stats, charts, quick search, activity feed
│   ├── books.html                 # Book catalog management table with CRUD controls
│   ├── book_form.html             # Add / Edit book form with server-side validation
│   ├── search_lab.html            # Interactive searching playground with animations
│   ├── sorting_lab.html           # Interactive sorting playground with dynamic array bars
│   ├── complexity.html            # Theoretical asymptotic complexity reference
│   ├── analytics.html             # Performance benchmarking suite with Chart.js
│   └── about.html                 # Academic metadata, team members, course info
├── static/
│   ├── css/
│   │   └── style.css              # Custom dark navy/indigo CSS design system
│   └── js/
│       ├── main.js                # Core JS utilities and alert dismissers
│       ├── search.js              # Search laboratory interactive animation logic
│       ├── sorting.js             # Sorting laboratory bar visualizer and playback
│       └── analytics.js           # Live benchmark runner and Chart.js integration
├── screenshots/                   # Genuine 1440x900 screenshots captured from live app
│   ├── 01_dashboard.png
│   ├── 02_book_catalog.png
│   ├── 03_add_book.png
│   ├── 04_search_lab.png
│   ├── 05_binary_search_steps.png
│   ├── 06_search_result.png
│   ├── 07_sorting_lab.png
│   ├── 08_sorting_result.png
│   ├── 09_complexity_analyzer.png
│   ├── 10_performance_analytics.png
│   ├── 11_database_books.png
│   └── 12_about_team.png
├── tests/                         # Pytest test suite (91 passing tests)
│   ├── test_searching.py          # Search unit tests (found, missing, duplicates)
│   ├── test_sorting.py            # Sort unit tests against Python's sorted()
│   ├── test_database.py           # Database CRUD, constraints, stats tests
│   └── test_routes.py             # Flask route and API endpoint tests
├── presentation/
│   ├── generate_presentation.py   # python-pptx generation script
│   └── Library_Book_Searching_and_Sorting_System.pptx # 13-slide widescreen deck
└── docs/
    └── project_report.md          # Comprehensive academic project report
```

---

## 3. Installation & Setup Instructions

### Prerequisites
- Windows 11 / Windows 10 (or Linux / macOS)
- Python 3.12+ installed with `pip` available in PATH
- Modern web browser (Chrome, Edge, Firefox)

### Setup via `run.bat` (Recommended for Windows)
Simply double-click `run.bat` or run:
```cmd
run.bat
```
This script automatically:
1. Checks for Python 3.12+.
2. Creates a virtual environment `venv` if missing.
3. Installs all dependencies from `requirements.txt`.
4. Initializes and seeds the SQLite database with 24 books.
5. Starts the Flask web server at `http://127.0.0.1:5000`.

### Manual Setup via Terminal / VS Code PowerShell
```powershell
# Navigate into the project folder
cd library_book_search_sort

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install requirements
pip install -r requirements.txt

# Seed the database
python database/seed.py

# Launch the application
python app.py
```
Open your browser and navigate to: **`http://127.0.0.1:5000`**

---

## 4. Running Automated Tests

To execute the complete 91-test verification suite:
```powershell
python -m pytest tests -v
```
All tests verify:
- Linear Search and Binary Search edge cases (empty lists, duplicates, missing values, sorted preconditions).
- All 5 sorting algorithms across random, already-sorted, reverse-sorted, duplicates, negative numbers, and single elements.
- SQLite CRUD durability, unique book ID constraint enforcement, and activity logging.
- Flask endpoints, HTTP status codes, and JSON response schemas.

---

## 5. Capturing Screenshots & Generating PowerPoint

### Automated Screenshot Capture
To capture fresh 1440x900 screenshots directly from the active local application:
```powershell
python capture_screenshots.py
```
Screenshots are saved into the `screenshots/` directory.

### Generating the 13-Slide PowerPoint
Run `generate_ppt.bat` or execute:
```powershell
python presentation/generate_presentation.py
```
This compiles `presentation/Library_Book_Searching_and_Sorting_System.pptx` featuring:
- Exactly 13 slides in 16:9 widescreen format.
- Dark navy/indigo visual theme consistent with the web application.
- Real PowerPoint text boxes, shapes, callouts, and architecture diagrams.
- Embedded high-resolution screenshots from the live application.
- Complete student and university credentials on title, conclusion, and about slides.

---

## 6. Key Features & Academic Value

- **Real Database CRUD:** Add, edit, delete, view, search, and reseed book records with full SQLite persistence.
- **Pure Algorithm Implementations:** Custom algorithms written from first principles with comparison counting and memory movement tracking.
- **Pedagogical Visualizers:** Interactive playback with Play, Pause, Step Next, and speed adjustment sliders.
- **High-Precision Benchmarks:** Benchmarks measured with `time.perf_counter_ns()` over synthetic datasets ($n=100$ to $n=2000$) rendered on dynamic Chart.js canvases.
