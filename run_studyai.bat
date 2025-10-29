@echo off
echo ========================================
echo StudyAI - Premium Learning Platform
echo ========================================
echo.

if not exist .venv (
    echo Virtual environment not found!
    echo Please run setup.bat first.
    echo.
    pause
    exit /b 1
)

echo Starting StudyAI...
echo.
call .venv\Scripts\activate.bat
streamlit run study_ai.py

pause
