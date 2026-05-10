@echo off
echo Stopping existing background processes for Kisan Mitra...

:: Kill processes holding port 8000 and 8501
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8000') do (
    if %%a neq 0 taskkill /F /PID %%a 2>nul
)
for /f "tokens=5" %%a in ('netstat -aon ^| findstr :8501') do (
    if %%a neq 0 taskkill /F /PID %%a 2>nul
)

timeout /t 2 /nobreak >nul

echo Starting Kisan Mitra AI Backend...
set PYTHONPATH=.
start cmd /k "uvicorn api_backend.main:app --host 127.0.0.1 --port 8000"

echo Starting Kisan Mitra Streamlit Frontend...
start cmd /k "streamlit run streamlit_app.py"

echo Both services are booting up!
