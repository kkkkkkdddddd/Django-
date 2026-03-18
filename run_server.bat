@echo off
setlocal

cd /d "%~dp0"

REM Pick Python executable (python first, then py -3)
set "PY=python"
where python >nul 2>nul || set "PY=py -3"

echo [Eurostar] Using: %PY%
echo [Eurostar] Project dir: %CD%
echo.

call %PY% manage.py check
if errorlevel 1 goto :error

call %PY% manage.py migrate
if errorlevel 1 goto :error

REM Open browser (non-blocking)
start "Eurostar DB" http://127.0.0.1:8000/

echo.
echo [Eurostar] Starting Django dev server at http://127.0.0.1:8000/
echo [Eurostar] Press CTRL+BREAK to stop.
echo.

call %PY% manage.py runserver
goto :eof

:error
echo.
echo [Eurostar] ERROR: startup failed. See messages above.
echo.
pause
exit /b 1
