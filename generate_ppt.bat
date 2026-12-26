@echo off
setlocal

echo =====================================================================
echo  Regenerating 13-Slide Editable PowerPoint Presentation (.pptx)
echo =====================================================================
echo.

if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
)

python presentation\generate_presentation.py

if %ERRORLEVEL% EQU 0 (
    echo.
    echo [SUCCESS] Presentation generated successfully at:
    echo presentation\Library_Book_Searching_and_Sorting_System.pptx
) else (
    echo.
    echo [ERROR] Presentation generation encountered an error.
)

pause
