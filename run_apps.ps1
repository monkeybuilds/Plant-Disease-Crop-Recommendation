#!/usr/bin/env powershell
# AgriSens Launcher Script (PowerShell)
# Start both Streamlit apps for the AgriSens project

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ProjectRoot

Write-Host "🚀 AgriSens Project Launcher" -ForegroundColor Green
Write-Host "=============================" -ForegroundColor Green
Write-Host ""

# Activate venv
& '.\\.venv\Scripts\Activate.ps1'

Write-Host "✓ Virtual environment activated" -ForegroundColor Green
Write-Host ""

# Start Crop Recommendation app
Write-Host "📊 Starting Crop Recommendation app on port 8501..." -ForegroundColor Cyan
$crop_job = Start-Process powershell -ArgumentList "-NoExit -Command", "cd '$ProjectRoot'; & '.\\.venv\Scripts\Activate.ps1'; python -m streamlit run '.\CROP-RECOMMENDATION\webapp.py' --server.port 8501" -PassThru
Write-Host "   ✓ Crop app PID: $($crop_job.Id)" -ForegroundColor Gray

Start-Sleep -Seconds 3

# Start Plant Disease app
Write-Host "🌱 Starting Plant Disease Identification app on port 8502..." -ForegroundColor Cyan
$disease_job = Start-Process powershell -ArgumentList "-NoExit -Command", "cd '$ProjectRoot'; & '.\\.venv\Scripts\Activate.ps1'; python -m streamlit run '.\PLANT-DISEASE-IDENTIFICATION\main.py' --server.port 8502" -PassThru
Write-Host "   ✓ Disease app PID: $($disease_job.Id)" -ForegroundColor Gray

Write-Host ""
Write-Host "🌐 Apps are running at:" -ForegroundColor Green
Write-Host "   • Crop Recommendation: http://localhost:8501" -ForegroundColor Yellow
Write-Host "   • Plant Disease ID:    http://localhost:8502" -ForegroundColor Yellow
Write-Host ""
Write-Host "⏹️  To stop the apps, close the app windows or press Ctrl+C in them." -ForegroundColor Yellow
Write-Host "Press Ctrl+C here to close this launcher window." -ForegroundColor Yellow
Write-Host ""

# Wait for user to stop
while ($true) {
    Start-Sleep -Seconds 10
}
