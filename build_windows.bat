@echo off
REM Build script for Windows
REM Creates a standalone .exe executable for Windows

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Clean previous builds
rmdir /s /q build dist 2>nul
del *.spec 2>nul

REM Build for Windows
echo ================================
echo Building Motor DC UI for Windows
echo ================================
echo.

pyinstaller ^
    --onedir ^
    --windowed ^
    --name "MotorDC_UI" ^
    --icon=None ^
    --hidden-import=scipy ^
    --hidden-import=scipy.linalg ^
    --hidden-import=scipy.signal ^
    --hidden-import=numpy ^
    --hidden-import=matplotlib ^
    --hidden-import=matplotlib.backends.backend_qt5agg ^
    --hidden-import=matplotlib.figure ^
    --hidden-import=PyQt5.QtCore ^
    --hidden-import=PyQt5.QtGui ^
    --hidden-import=PyQt5.QtWidgets ^
    motor_dc_ui.py

echo.
echo ================================
echo Build complete!
echo ================================
echo.
echo Executable location:
echo   dist\MotorDC_UI\MotorDC_UI.exe
echo.
echo To run the app:
echo   dist\MotorDC_UI\MotorDC_UI.exe
echo.
pause
