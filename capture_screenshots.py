import os
import sys
import time
import subprocess
from playwright.sync_api import sync_playwright

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOT_DIR = os.path.join(BASE_DIR, 'screenshots')
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

PORT = 5005
BASE_URL = f"http://127.0.0.1:{PORT}"

def capture_all():
    print("[Capturer] Starting Flask background server on port", PORT)
    env = os.environ.copy()
    env['PORT'] = str(PORT)
    env['PYTHONUNBUFFERED'] = '1'
    
    server_proc = subprocess.Popen(
        [sys.executable, os.path.join(BASE_DIR, 'app.py')],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    # Allow server time to spin up
    time.sleep(3)

    try:
        with sync_playwright() as p:
            print("[Capturer] Launching Playwright Chromium at 1440x900...")
            # Use Chrome executable if needed or standard chromium
            chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            if os.path.exists(chrome_path):
                browser = p.chromium.launch(executable_path=chrome_path, headless=True)
            else:
                browser = p.chromium.launch(headless=True)

            context = browser.new_context(viewport={"width": 1440, "height": 900})
            page = context.new_page()

            # 1. Dashboard
            print("[1/12] Capturing 01_dashboard.png...")
            page.goto(f"{BASE_URL}/", wait_until="networkidle")
            page.wait_for_timeout(1500)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "01_dashboard.png"))

            # 2. Book Catalog
            print("[2/12] Capturing 02_book_catalog.png...")
            page.goto(f"{BASE_URL}/books", wait_until="networkidle")
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "02_book_catalog.png"))

            # 11. Database Persisted Records
            print("[3/12] Capturing 11_database_books.png...")
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "11_database_books.png"))

            # 3. Add Book Form
            print("[4/12] Capturing 03_add_book.png...")
            page.goto(f"{BASE_URL}/books/add", wait_until="networkidle")
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "03_add_book.png"))

            # 4. Search Lab Initial
            print("[5/12] Capturing 04_search_lab.png...")
            page.goto(f"{BASE_URL}/search-lab", wait_until="networkidle")
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "04_search_lab.png"))

            # 5. Search Steps & 6. Search Result
            print("[6/12] Running Search to capture 05_binary_search_steps.png...")
            page.fill('#search-target', '108')
            page.click('#btn-run-search')
            page.wait_for_timeout(800)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "05_binary_search_steps.png"))

            print("[7/12] Capturing 06_search_result.png...")
            page.wait_for_timeout(2500)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "06_search_result.png"))

            # 7. Sorting Lab Initial
            print("[8/12] Capturing 07_sorting_lab.png...")
            page.goto(f"{BASE_URL}/sorting-lab", wait_until="networkidle")
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "07_sorting_lab.png"))

            # 8. Sorting Result
            print("[9/12] Running Sort to capture 08_sorting_result.png...")
            page.click('#btn-run-sort')
            # Wait for animation to finish
            page.wait_for_timeout(4000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "08_sorting_result.png"))

            # 9. Complexity Analyzer
            print("[10/12] Capturing 09_complexity_analyzer.png...")
            page.goto(f"{BASE_URL}/complexity", wait_until="networkidle")
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "09_complexity_analyzer.png"))

            # 10. Performance Analytics
            print("[11/12] Capturing 10_performance_analytics.png...")
            page.goto(f"{BASE_URL}/analytics", wait_until="networkidle")
            # Allow time for benchmark execution and Chart.js animations
            page.wait_for_timeout(4500)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "10_performance_analytics.png"))

            # 12. About Team
            print("[12/12] Capturing 12_about_team.png...")
            page.goto(f"{BASE_URL}/about", wait_until="networkidle")
            page.wait_for_timeout(1000)
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "12_about_team.png"))

            browser.close()
            print("[Capturer] All 12 real screenshots captured successfully!")

    finally:
        print("[Capturer] Shutting down Flask background server...")
        server_proc.terminate()
        server_proc.kill()

if __name__ == '__main__':
    capture_all()
