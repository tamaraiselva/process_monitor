@echo off
echo ============================================================
echo SYSTEM MONITOR DASHBOARD - STARTING DEMO
echo ============================================================
echo.

echo Starting Django server...
cd backend\monitor
start "Django Server" cmd /k ".venv\Scripts\activate.bat && python manage.py runserver 127.0.0.1:8000"

echo Waiting for server to start...
timeout /t 5 /nobreak > nul

echo.
echo Server should be running at: http://127.0.0.1:8000
echo.
echo To send data from agent:
echo 1. Open another command prompt
echo 2. Navigate to the agent folder
echo 3. Run: .venv\Scripts\activate.bat && python agent.py
echo.
echo Press any key to open the web interface...
pause > nul

start http://127.0.0.1:8000

echo.
echo Demo started! Check the web interface and run the agent to see data.
pause