@echo off
REM GitHub Push Script for HRMS Flask Application
REM Run this script to automatically push to GitHub

setlocal enabledelayedexpansion

echo.
echo ============================================================
echo          GITHUB PUSH SCRIPT - HRMS Flask App
echo ============================================================
echo.

REM Step 1: Get GitHub username
set /p GITHUB_USERNAME="Enter your GitHub username: "
echo.

REM Step 2: Configure Git
echo [1/6] Configuring Git...
git config --global user.name "Sandesh Naik"
git config --global user.email "sandeshnaik525@gmail.com"
echo ✅ Git configured
echo.

REM Step 3: Remove old remote
echo [2/6] Removing old remote connection...
git remote remove origin 2>nul
echo ✅ Old remote removed (if existed)
echo.

REM Step 4: Add new GitHub remote
echo [3/6] Adding GitHub remote...
git remote add origin https://github.com/%GITHUB_USERNAME%/HRMS-Flask-Application.git
git remote -v
echo ✅ Remote added
echo.

REM Step 5: Create .gitignore
echo [4/6] Creating .gitignore file...
(
    echo __pycache__/
    echo *.py[cod]
    echo *$py.class
    echo .Python
    echo venv/
    echo ENV/
    echo build/
    echo dist/
    echo *.egg-info/
    echo instance/
    echo *.db
    echo *.sqlite
    echo .vscode/
    echo .idea/
    echo .env
    echo *.log
) > .gitignore
echo ✅ .gitignore created
echo.

REM Step 6: Stage and commit
echo [5/6] Staging and committing changes...
git add .
git commit -m "Initial commit: Complete HRMS Flask Application

Features:
- Employee Management (CRUD Operations)
- Attendance Tracking (Check-in/Check-out)
- Department-wise Reports and Analytics
- Responsive Web UI Design
- Input Validation (Phone digits-only)
- SQLite Database

Files Included:
- Flask Backend with RESTful API
- HTML Templates (5 pages)
- CSS Styling (Responsive Design)
- JavaScript Functionality
- SQLAlchemy Models
- Complete Documentation
- Production Ready Code"

echo ✅ Changes committed
echo.

REM Step 7: Push to GitHub
echo [6/6] Pushing to GitHub...
git branch -M main
git push -u origin main

if !errorlevel! equ 0 (
    echo.
    echo ============================================================
    echo ✅ SUCCESS! Code pushed to GitHub
    echo ============================================================
    echo.
    echo Repository URL:
    echo https://github.com/%GITHUB_USERNAME%/HRMS-Flask-Application
    echo.
    echo What to do next:
    echo 1. Go to your GitHub repository
    echo 2. Add a description in Settings
    echo 3. Add topics: python, flask, hrms, employee-management
    echo 4. Share your repository link!
    echo.
) else (
    echo.
    echo ============================================================
    echo ❌ ERROR during push!
    echo ============================================================
    echo.
    echo Possible reasons:
    echo - Internet connection issue
    echo - Incorrect GitHub username
    echo - GitHub repository not created yet
    echo.
    echo Please check and try again!
    echo.
)

pause
