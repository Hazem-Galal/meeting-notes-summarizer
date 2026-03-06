# Quick GitHub Push Script for Windows
# This script will initialize git and push to GitHub

Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "GitHub Quick Push Script" -ForegroundColor Yellow
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Check if git is installed
try {
    $null = git --version
    Write-Host "Git is installed" -ForegroundColor Green
} catch {
    Write-Host "Git is not installed" -ForegroundColor Red
    Write-Host "Install from: https://git-scm.com/downloads" -ForegroundColor Yellow
    exit 1
}

Write-Host ""

# Get GitHub username
$username = Read-Host "Enter your GitHub username"

if ([string]::IsNullOrWhiteSpace($username)) {
    Write-Host "Username is required" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Repository will be created at:" -ForegroundColor White
Write-Host "https://github.com/$username/meeting-notes-summarizer" -ForegroundColor Cyan
Write-Host ""

# Initialize git if not already initialized
if (-not (Test-Path ".git")) {
    Write-Host "Initializing git repository..." -ForegroundColor Yellow
    git init
    Write-Host "Git initialized" -ForegroundColor Green
} else {
    Write-Host "Git already initialized" -ForegroundColor Green
}

Write-Host ""
Write-Host "Adding files..." -ForegroundColor Yellow
git add .

Write-Host ""
Write-Host "Creating commit..." -ForegroundColor Yellow
git commit -m "Initial commit: Meeting Notes Summarizer with AWS Bedrock"

Write-Host ""
Write-Host "Adding remote..." -ForegroundColor Yellow
$remoteUrl = "https://github.com/$username/meeting-notes-summarizer.git"
git remote add origin $remoteUrl 2>$null
if ($LASTEXITCODE -ne 0) {
    git remote set-url origin $remoteUrl
}

Write-Host ""
Write-Host "Pushing to GitHub..." -ForegroundColor Yellow
Write-Host "(You may need to enter your GitHub credentials)" -ForegroundColor Gray
git branch -M main
git push -u origin main

Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Done" -ForegroundColor Green
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Your repository is now at:" -ForegroundColor White
Write-Host "https://github.com/$username/meeting-notes-summarizer" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Visit your repository" -ForegroundColor White
Write-Host "2. Add topics/tags" -ForegroundColor White
Write-Host "3. Share on LinkedIn" -ForegroundColor White
Write-Host ""
