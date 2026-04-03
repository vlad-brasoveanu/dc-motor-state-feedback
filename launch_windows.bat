@echo off
REM Windows launcher - runs app without console window
REM For running the built executable (no terminal)
REM This hides the console window completely

start "" /B dist\MotorDC_UI\MotorDC_UI.exe
exit /b 0
