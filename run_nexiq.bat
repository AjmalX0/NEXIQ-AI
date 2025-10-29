@echo off
echo ========================================
echo NexIQ AI - Smart Learning Platform
echo ========================================
echo.

if not exist .venv (
    echo Virtual environment not found!
    echo Please run setup.bat first.
    echo.
    pause
    exit /b 1
)

echo Starting NexIQ AI...
echo.
call .venv\Scripts\activate.bat
streamlit run nexiq_ai.py

pause
