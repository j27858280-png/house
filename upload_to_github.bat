@echo off
REM House of Christ - Upload to GitHub Script
REM

echo.
echo ============================================
echo House of Christ - Upload to GitHub
echo ============================================
echo.

REM Check if Git is installed
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Git is not installed!
    echo Please download and install Git from: https://git-scm.com
    pause
    exit /b 1
)

echo ✅ Git is installed

REM Initialize Git
echo.
echo 📝 Initializing Git repository...
git init

REM Add all files
echo.
echo 📤 Adding all files...
git add .

REM Configure user (if not already configured)
echo.
echo 👤 Configuring Git user...
git config --local user.email "admin@houseofchrist.com"
git config --local user.name "House of Christ"

REM Create first commit
echo.
echo 💾 Creating first commit...
git commit -m "House of Christ - Medical Records System v1.0"

REM Add remote origin
echo.
echo 🔗 Adding remote repository...
git remote add origin https://github.com/propack98-collab/House-of-Christ.git

REM Push to GitHub
echo.
echo 🚀 Pushing to GitHub (this may take a moment)...
git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo ✅ ✅ ✅ SUCCESS! ✅ ✅ ✅
    echo.
    echo Your project is now on GitHub!
    echo Repository: https://github.com/propack98-collab/House-of-Christ
    echo.
    echo Next step: Deploy on Render.com
    echo 1. Go to https://render.com
    echo 2. Sign up with GitHub
    echo 3. Create new Web Service
    echo 4. Select your House-of-Christ repository
    echo 5. Enjoy your live application!
    echo.
) else (
    echo.
    echo ❌ Error pushing to GitHub
    echo Make sure:
    echo 1. You have Git installed
    echo 2. The repository exists on GitHub
    echo 3. You have internet connection
    echo.
)

pause
