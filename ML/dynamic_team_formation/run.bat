@echo off
cd /d %~dp0

echo ============================
echo Activating virtual environment
echo ============================

call venv\Scripts\activate

echo ============================
echo Running project
echo ============================

python main.py

pause
