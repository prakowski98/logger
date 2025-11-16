@echo off
REM Quick Start Script dla Keyloggera Edukacyjnego

echo ============================================================
echo   KEYLOGGER EDUKACYJNY - Quick Start
echo ============================================================
echo.

REM Sprawdz czy Python jest zainstalowany
python --version >nul 2>&1
if errorlevel 1 (
    echo BLAD: Python nie jest zainstalowany!
    echo Pobierz Python z: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/3] Sprawdzanie Pythona... OK
echo.

REM Instaluj zależności
echo [2/3] Instalowanie zaleznosci...
pip install -r requirements.txt
if errorlevel 1 (
    echo BLAD: Nie udalo sie zainstalowac zaleznosci!
    pause
    exit /b 1
)
echo.

echo [3/3] Uruchamianie keyloggera...
echo.
echo ============================================================
echo   Keylogger zostanie uruchomiony za 3 sekundy...
echo   Aby zatrzymac, nacisnij Ctrl+C
echo ============================================================
timeout /t 3

REM Uruchom keylogger
python keylogger.py

pause
