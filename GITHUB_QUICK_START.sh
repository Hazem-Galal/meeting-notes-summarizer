#!/bin/bash

# Quick GitHub Push Script
# This script will initialize git and push to GitHub

echo "=========================================="
echo "GitHub Quick Push Script"
echo "=========================================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed!"
    echo "Install from: https://git-scm.com/downloads"
    exit 1
fi

echo "✅ Git is installed"
echo ""

# Get GitHub username
read -p "Enter your GitHub username: " username

if [ -z "$username" ]; then
    echo "❌ Username is required!"
    exit 1
fi

echo ""
echo "Repository will be created at:"
echo "https://github.com/$username/meeting-notes-summarizer"
echo ""

# Initialize git if not already initialized
if [ ! -d ".git" ]; then
    echo "📦 Initializing git repository..."
    git init
    echo "✅ Git initialized"
else
    echo "✅ Git already initialized"
fi

echo ""
echo "📝 Adding files..."
git add .

echo ""
echo "💾 Creating commit..."
git commit -m "Initial commit: Meeting Notes Summarizer with AWS Bedrock"

echo ""
echo "🔗 Adding remote..."
git remote add origin "https://github.com/$username/meeting-notes-summarizer.git" 2>/dev/null || \
git remote set-url origin "https://github.com/$username/meeting-notes-summarizer.git"

echo ""
echo "🚀 Pushing to GitHub..."
git branch -M main
git push -u origin main

echo ""
echo "=========================================="
echo "✅ Done!"
echo "=========================================="
echo ""
echo "Your repository is now at:"
echo "https://github.com/$username/meeting-notes-summarizer"
echo ""
echo "Next steps:"
echo "1. Visit your repository"
echo "2. Add topics/tags"
echo "3. Share on LinkedIn!"
echo ""
