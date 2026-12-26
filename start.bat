@echo off
cd /d "%~dp0"
if not exist fieldsense.pt (
  echo This is not your project folder: fieldsense.pt was not found.
  pause
  exit /b
)
python -m pip install -r requirements.txt
if errorlevel 1 (
  pause
  exit /b
)
start "" cmd /c "timeout /t 8 >nul & start http://localhost:5000"
python web.py
pause
