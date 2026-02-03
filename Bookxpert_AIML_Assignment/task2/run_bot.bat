@echo off
echo Starting Recipe Chatbot...

cd src

echo Generating Data (if missing)...
if not exist recipes_dataset.json (
    python prepare_data.py
)

echo Starting API Server in a new window...
start "Recipe API" python run_api.py

echo Waiting for API to initialize...
timeout /t 10

echo Starting Streamlit UI...
streamlit run chat_ui.py

pause
