@echo off
echo ========================================
echo AI Learning Platform - Starting...
echo ========================================
echo.

if not exist .venv (
    echo Error: Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Starting Streamlit application...
streamlit run main_app.py

pause
