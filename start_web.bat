@echo off
cd /d "%~dp0"
echo.
echo [Info] http://127.0.0.1:8765/  (no login)
echo.
".venv\Scripts\python.exe" main.py
pause
