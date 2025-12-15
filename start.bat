@echo off
echo Starting Weather Bot...
echo.
echo Starting Backend Server...
start "Backend" cmd /k "venv\Scripts\activate && python run_backend.py"
timeout /t 3 /nobreak > nul
echo.
echo Starting UI...
start "UI" cmd /k "venv\Scripts\activate && python run_ui.py"
echo.
echo Weather Bot is starting...
echo Backend: http://127.0.0.1:8000
echo UI: http://localhost:8501
pause