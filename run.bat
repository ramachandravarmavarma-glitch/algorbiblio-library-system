@echo off
setlocal enabledelayedexpansion

echo =====================================================================
echo  AlgorBiblio: Library Book Searching and Sorting System (DAA NYAI501)
echo  Sandip University - Division D, Group 5
echo =====================================================================
echo.

:: 1. Check for Python
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not found in your system PATH.
    echo Please install Python 3.12+ from https://www.python.org/
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo [INFO] Detected: !PYTHON_VERSION!

:: 2. Create Virtual Environment if not exists
if not exist "venv" (
    echo [INFO] Creating virtual environment (venv)...
    python -m venv venv
    if %ERRORLEVEL% NEQ 0 (
        echo [ERROR] Failed to create virtual environment.
        pause
        exit /b 1
    )
)

:: 3. Activate Virtual Environment
call venv\Scripts\activate.bat

:: 4. Install Dependencies
echo [INFO] Checking and installing required dependencies...
python -m pip install --quiet --upgrade pip
python -m pip install --quiet -r requirements.txt

:: 5. Initialize Database & Seed Demonstration Records
echo [INFO] Initializing SQLite database and verifying sample records...
python database\seed.py

:: 6. Launch Application
echo.
echo =====================================================================
echo  Application is starting locally!
echo  Open your web browser and navigate to:
echo  >>>  http://127.0.0.1:5000  <<<
echo =====================================================================
echo.
echo Press CTRL+C to stop the server when finished.
echo.

python app.py
pause
