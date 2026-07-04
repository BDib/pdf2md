@echo off
REM PDF2MD Build Wrapper
REM This script calls build.py to handle the executable creation.

python build.py --method pyinstaller

if %ERRORLEVEL% NEQ 0 (
    echo Build failed.
    pause
    exit /b %ERRORLEVEL%
)

echo Build successful. Results are in the 'dist' folder.
pause
