@echo off
echo ╔══════════════════════════════════════╗
echo ║      AJS FeeConverter — Build        ║
echo ╚══════════════════════════════════════╝
echo.

set "PYTHON_EXE=.venv\Scripts\python.exe"
set "OUTPUT_DIR=FEECONVERTER_RELEASE"

if not exist "%PYTHON_EXE%" (
    echo Virtual environment python not found at %PYTHON_EXE%
    echo Please create the venv first.
    pause
    exit /b 1
)

REM Install / upgrade dependencies
echo [1/2] Installing dependencies...
"%PYTHON_EXE%" -m pip install -r requirements.txt
echo.

REM Build the executable
echo [2/2] Building executable with PyInstaller...
"%PYTHON_EXE%" -m PyInstaller ^
    --onefile ^
    --windowed ^
    --collect-data tkinterdnd2 ^
    --name "FEECONVERTER" ^
    main.py

if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"
copy /Y "dist\FEECONVERTER.exe" "%OUTPUT_DIR%\FEECONVERTER.exe" >nul

echo.
echo ══════════════════════════════════════════
echo  Build complete!
echo  Executable is in:  dist\FEECONVERTER.exe
echo  Release copy is in:  %OUTPUT_DIR%\FEECONVERTER.exe
echo ══════════════════════════════════════════
pause
