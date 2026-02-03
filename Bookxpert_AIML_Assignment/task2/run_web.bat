@echo off
echo Starting Recipe Chatbot Web Interface...

cd src

echo Starting API Server...
start "Recipe API" python run_api.py

echo Waiting for API to initialize...
timeout /t 5

echo Opening Web Interface...
start http://127.0.0.1:8000/static/index.html

echo.
echo ========================================
echo Recipe ChefBot is now running!
echo ========================================
echo API: http://127.0.0.1:8000
echo Web UI: http://127.0.0.1:8000/static/index.html
echo API Docs: http://127.0.0.1:8000/docs
echo ========================================
echo.

pause
