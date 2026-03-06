# Push to GitHub - Complete Guide

## Prerequisites

1. **Git installed** - Check with: `git --version`
2. **GitHub account** - Sign up at https://github.com
3. **GitHub CLI (optional)** - Or use web interface

---

## Method 1: Using GitHub CLI (Easiest)

### Step 1: Install GitHub CLI (if not installed)

**Windows:**
```powershell
winget install GitHub.cli
```

Or download from: https://cli.github.com/

### Step 2: Login to GitHub
```bash
gh auth login
```
Follow the prompts to authenticate.

### Step 3: Initialize and Push
```bash
# Initialize git repository
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Meeting Notes Summarizer with AWS Bedrock"

# Create GitHub repo and push
gh repo create meeting-notes-summarizer --public --source=. --push
```

Done! Your repo is now on GitHub! 🎉

---

## Method 2: Using Git + GitHub Web (Manual)

### Step 1: Create Repository on GitHub

1. Go to: https://github.com/new
2. **Repository name:** `meeting-notes-summarizer`
3. **Description:** `AI-powered meeting notes summarizer using AWS Bedrock, Lambda, and Streamlit`
4. **Visibility:** Public (or Private)
5. **DON'T** initialize with README (we already have one)
6. Click **"Create repository"**

### Step 2: Initialize Local Repository

```bash
# Initialize git
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Meeting Notes Summarizer with AWS Bedrock"
```

### Step 3: Connect to GitHub

Replace `YOUR-USERNAME` with your GitHub username:

```bash
# Add remote
git remote add origin https://github.com/YOUR-USERNAME/meeting-notes-summarizer.git

# Push to GitHub
git branch -M main
git push -u origin main
```

---

## Method 3: Using VS Code (If you use VS Code)

### Step 1: Initialize Repository

1. Open VS Code in your project folder
2. Click **Source Control** icon (left sidebar)
3. Click **"Initialize Repository"**
4. Click **"+"** to stage all files
5. Enter commit message: `Initial commit: Meeting Notes Summarizer`
6. Click **✓** to commit

### Step 2: Publish to GitHub

1. Click **"Publish to GitHub"** button
2. Choose **Public** or **Private**
3. Select files to include (all should be selected)
4. Click **"OK"**

Done! VS Code will create the repo and push for you! 🎉

---

## Verify Your Repository

After pushing, visit:
```
https://github.com/YOUR-USERNAME/meeting-notes-summarizer
```

You should see:
- ✅ All your files
- ✅ README.md displayed
- ✅ Professional project structure

---

## Important: Protect Your Secrets! 🔒

The `.gitignore` file is already configured to exclude:
- ✅ `.env` file (contains API keys)
- ✅ AWS credentials
- ✅ Python cache files
- ✅ Test files

**Never commit:**
- AWS Access Keys
- API endpoints (if sensitive)
- Personal information

---

## Add a Great README Badge

Add this to the top of your README.md:

```markdown
# Meeting Notes Summarizer

[![AWS](https://img.shields.io/badge/AWS-Bedrock-orange)](https://aws.amazon.com/bedrock/)
[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28-red)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
```

---

## Update Repository Later

When you make changes:

```bash
# Check status
git status

# Add changed files
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push
```

---

## Common Issues & Solutions

### "Git not found"
Install Git: https://git-scm.com/downloads

### "Permission denied"
Use HTTPS instead of SSH, or set up SSH keys:
https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### "Repository already exists"
```bash
git remote set-url origin https://github.com/YOUR-USERNAME/meeting-notes-summarizer.git
git push -u origin main --force
```

### "Large files"
If you have large files, use Git LFS:
```bash
git lfs install
git lfs track "*.pdf"
git add .gitattributes
```

---

## Make Your Repo Stand Out

### 1. Add Topics (Tags)
On GitHub repo page:
- Click ⚙️ (Settings gear) next to "About"
- Add topics: `aws`, `bedrock`, `ai`, `streamlit`, `lambda`, `python`, `serverless`

### 2. Add a License
```bash
# Create LICENSE file
echo "MIT License" > LICENSE
git add LICENSE
git commit -m "Add MIT license"
git push
```

### 3. Add Screenshots
Create a `screenshots/` folder and add images of your app.

### 4. Enable GitHub Pages (Optional)
Host your HTML frontend:
1. Go to repo Settings → Pages
2. Source: Deploy from branch
3. Branch: main, folder: /frontend
4. Save

Your frontend will be at:
```
https://YOUR-USERNAME.github.io/meeting-notes-summarizer/
```

---

## Quick Commands Reference

```bash
# Clone your repo (on another machine)
git clone https://github.com/YOUR-USERNAME/meeting-notes-summarizer.git

# Pull latest changes
git pull

# Create a new branch
git checkout -b feature-name

# Switch branches
git checkout main

# View commit history
git log --oneline

# Undo last commit (keep changes)
git reset --soft HEAD~1
```

---

## Share Your Project

Add this to your LinkedIn/Portfolio:

**Project Title:** AI-Powered Meeting Notes Summarizer

**Description:**
Built a serverless application using AWS Bedrock (Claude 3), Lambda, and Streamlit to automatically transform meeting transcripts into structured summaries with action items, decisions, and insights.

**Tech Stack:** Python, AWS Bedrock, Lambda, API Gateway, S3, Streamlit, HTML/CSS/JS

**GitHub:** https://github.com/YOUR-USERNAME/meeting-notes-summarizer

---

## Done! 🎉

Your project is now on GitHub and ready to showcase in your portfolio!

**Next Steps:**
1. ⭐ Star your own repo (why not? 😄)
2. 📝 Add more details to README
3. 📸 Add screenshots
4. 🔗 Share on LinkedIn
5. 💼 Add to your resume/portfolio

Happy coding! 🚀
