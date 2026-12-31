@echo off
cd /d "%~dp0"

echo ============================
echo    HAPPY NEW YEAR 2027!
echo ============================
echo.

python collector.py

echo.
echo Opening SOC Dashboard...

python dashboard.py

pause