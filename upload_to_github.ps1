# House of Christ - Upload to GitHub Script
# PowerShell Version

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "House of Christ - Upload to GitHub" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Check if Git is installed
try {
    git --version | Out-Null
    Write-Host "✅ Git is installed" -ForegroundColor Green
} catch {
    Write-Host "❌ Git is not installed!" -ForegroundColor Red
    Write-Host "Please download and install Git from: https://git-scm.com" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Initialize Git
Write-Host ""
Write-Host "📝 Initializing Git repository..." -ForegroundColor Yellow
git init

# Add all files
Write-Host ""
Write-Host "📤 Adding all files..." -ForegroundColor Yellow
git add .

# Configure user
Write-Host ""
Write-Host "👤 Configuring Git user..." -ForegroundColor Yellow
git config --local user.email "admin@houseofchrist.com"
git config --local user.name "House of Christ"

# Create first commit
Write-Host ""
Write-Host "💾 Creating first commit..." -ForegroundColor Yellow
git commit -m "House of Christ - Medical Records System v1.0"

# Add remote origin
Write-Host ""
Write-Host "🔗 Adding remote repository..." -ForegroundColor Yellow
git remote add origin https://github.com/propack98-collab/House-of-Christ.git

# Push to GitHub
Write-Host ""
Write-Host "🚀 Pushing to GitHub (this may take a moment)..." -ForegroundColor Cyan

try {
    git push -u origin main 2>&1
    
    Write-Host ""
    Write-Host "✅ ✅ ✅ SUCCESS! ✅ ✅ ✅" -ForegroundColor Green
    Write-Host ""
    Write-Host "Your project is now on GitHub!" -ForegroundColor Green
    Write-Host "Repository: https://github.com/propack98-collab/House-of-Christ" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Next step: Deploy on Render.com" -ForegroundColor Yellow
    Write-Host "1. Go to https://render.com" -ForegroundColor White
    Write-Host "2. Sign up with GitHub" -ForegroundColor White
    Write-Host "3. Create new Web Service" -ForegroundColor White
    Write-Host "4. Select your House-of-Christ repository" -ForegroundColor White
    Write-Host "5. Enjoy your live application!" -ForegroundColor White
    Write-Host ""
} catch {
    Write-Host ""
    Write-Host "❌ Error pushing to GitHub" -ForegroundColor Red
    Write-Host "Make sure:" -ForegroundColor Yellow
    Write-Host "1. You have Git installed" -ForegroundColor White
    Write-Host "2. The repository exists on GitHub" -ForegroundColor White
    Write-Host "3. You have internet connection" -ForegroundColor White
    Write-Host ""
}

Read-Host "Press Enter to exit"
