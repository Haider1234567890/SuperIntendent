
@echo off

title SUPERINTENDENT SYSTEM

cd /d "%~dp0"

echo.
echo ========================================
echo       SUPERINTENDENT INITIALISING
echo ========================================
echo.

if not exist ".venv\Scripts\python.exe" (
    echo ERROR: Python environment not found.
    pause
    exit /b 1
)

".venv\Scripts\python.exe" app.py

pause
