# Launcher script to start both Streamlit apps in separate PowerShell windows
$repo = Split-Path -Parent $MyInvocation.MyCommand.Definition
$venvActivate = Join-Path $repo ".venv\Scripts\Activate.ps1"
$crop = "& \"$venvActivate\"; python -m streamlit run \"$repo\CROP-RECOMMENDATION\webapp.py\" --server.port 8501"
$disease = "& \"$venvActivate\"; python -m streamlit run \"$repo\PLANT-DISEASE-IDENTIFICATION\main.py\" --server.port 8502"

Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location \"$repo\"; $crop"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location \"$repo\"; $disease"
Write-Host "Started both apps in new PowerShell windows."