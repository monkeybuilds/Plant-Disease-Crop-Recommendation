@echo off
REM AgriSens Launcher Script
REM Start both Streamlit apps for the AgriSens project

echo Activating Python virtual environment...
call .venv\Scripts\activate.bat

echo Starting Crop Recommendation app on port 8501...
start cmd /k python -m streamlit run .\CROP-RECOMMENDATION\webapp.py --server.port 8501

echo.
echo Starting Plant Disease Identification app on port 8502...
start cmd /k python -m streamlit run .\PLANT-DISEASE-IDENTIFICATION\main.py --server.port 8502

echo.
echo Both apps are starting:
echo   - Crop Recommendation: http://localhost:8501
echo   - Plant Disease: http://localhost:8502
echo.
echo Close this window when done, or press Ctrl+C in the app windows to stop.
timeout /t 5
