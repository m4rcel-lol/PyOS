@echo off
echo.
echo ====================================
echo Git Repository Initialization
echo ====================================
echo.

REM Check if git is installed
where git >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Git is not installed!
    echo.
    echo Please download and install Git from:
    echo https://git-scm.com/downloads
    echo.
    pause
    exit /b 1
)

echo Step 1: Initializing Git repository...
git init
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to initialize repository
    pause
    exit /b 1
)
echo OK!
echo.

echo Step 2: Adding all files...
git add .
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to add files
    pause
    exit /b 1
)
echo OK!
echo.

echo Step 3: Creating initial commit...
git commit -m "Initial commit: PyOS v1.0 - Complete Python Operating System Simulator"
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to create commit
    pause
    exit /b 1
)
echo OK!
echo.

echo ====================================
echo Git repository initialized!
echo ====================================
echo.
echo Next steps:
echo 1. Create a repository on GitHub: https://github.com/new
echo 2. Run these commands (replace YOUR_USERNAME):
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/PyOS.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo Or see GITHUB_UPLOAD.md for detailed instructions
echo.
pause
