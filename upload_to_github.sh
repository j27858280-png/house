#!/bin/bash

# House of Christ - Upload to GitHub Script
# Bash Version for Mac/Linux

echo ""
echo "============================================"
echo "House of Christ - Upload to GitHub"
echo "============================================"
echo ""

# Check if Git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed!"
    echo "Please install Git from: https://git-scm.com"
    exit 1
fi

echo "✅ Git is installed"

# Initialize Git
echo ""
echo "📝 Initializing Git repository..."
git init

# Add all files
echo ""
echo "📤 Adding all files..."
git add .

# Configure user
echo ""
echo "👤 Configuring Git user..."
git config --local user.email "admin@houseofchrist.com"
git config --local user.name "House of Christ"

# Create first commit
echo ""
echo "💾 Creating first commit..."
git commit -m "House of Christ - Medical Records System v1.0"

# Add remote origin
echo ""
echo "🔗 Adding remote repository..."
git remote add origin https://github.com/propack98-collab/House-of-Christ.git

# Push to GitHub
echo ""
echo "🚀 Pushing to GitHub (this may take a moment)..."

if git push -u origin main; then
    echo ""
    echo "✅ ✅ ✅ SUCCESS! ✅ ✅ ✅"
    echo ""
    echo "Your project is now on GitHub!"
    echo "Repository: https://github.com/propack98-collab/House-of-Christ"
    echo ""
    echo "Next step: Deploy on Render.com"
    echo "1. Go to https://render.com"
    echo "2. Sign up with GitHub"
    echo "3. Create new Web Service"
    echo "4. Select your House-of-Christ repository"
    echo "5. Enjoy your live application!"
    echo ""
else
    echo ""
    echo "❌ Error pushing to GitHub"
    echo "Make sure:"
    echo "1. You have Git installed"
    echo "2. The repository exists on GitHub"
    echo "3. You have internet connection"
    echo ""
fi
