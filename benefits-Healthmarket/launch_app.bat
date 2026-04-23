@echo off
REM Employee Benefits Marketplace - Windows Launch Script

cd /d "%~dp0"

echo Installing dependencies...
python -m pip install -r requirements.txt -q

echo Starting Employee Benefits Marketplace Application...
python main.py

pause
