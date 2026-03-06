# Complete Setup Guide

## Step 1: Install Python Packages

### Install All Packages at Once
```bash
pip install -r requirements-all.txt
```

### Or Install Individually
```bash
# Core AWS SDK
pip install boto3

# Streamlit Web App
pip install streamlit

# HTTP Requests
pip install requests

# Environment Variables
pip install python-dotenv
```

## Step 2: Configure Environment Variables

### Option A: Use .env File (Recommended)

1. The `.env` file is already created for you
2. Open `.env` in a text editor
3. Fill in your AWS credentials:

```env
# AWS Configuration
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=YOUR_ACCESS_KEY_HERE
AWS_SECRET_ACCESS_KEY=YOUR_SECRET_KEY_HERE

# Bedrock Configuration
BEDROCK_REGION=us-east-1
MODEL_ID=anthropic.claude-3-haiku-20240307-v1:0

# API Configuration
API_ENDPOINT=https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting
```

### Option B: Set Environment Variables Manually

**Windows PowerShell:**
```powershell
$env:AWS_REGION="us-east-1"
$env:BEDROCK_REGION="us-east-1"
$env:MODEL_ID="anthropic.claude-3-haiku-20240307-v1:0"
$env:API_ENDPOINT="https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting"
```

**Mac/Linux:**
```bash
export AWS_REGION="us-east-1"
export BEDROCK_REGION="us-east-1"
export MODEL_ID="anthropic.claude-3-haiku-20240307-v1:0"
export API_ENDPOINT="https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting"
```

## Step 3: Get AWS Credentials

### If You Don't Have AWS Credentials Yet:

1. Go to AWS Console: https://console.aws.amazon.com
2. Click your username (top right) → Security credentials
3. Scroll to "Access keys"
4. Click "Create access key"
5. Choose "Command Line Interface (CLI)"
6. Click "Next" → "Create access key"
7. Copy the Access Key ID and Secret Access Key
8. Paste them into your `.env` file

## Step 4: Verify Configuration

```bash
python config.py
```

You should see:
```
App Name: Meeting Notes Summarizer
Version: 1.0.0
AWS Region: us-east-1
Bedrock Region: us-east-1
Model ID: anthropic.claude-3-haiku-20240307-v1:0
API Endpoint: https://...
Store Results: False
Debug Mode: False

✅ Configuration is valid!
```

## Step 5: Run the App

### Option 1: Streamlit App (Recommended)
```bash
streamlit run streamlit_app.py
```

Or with environment variables:
```bash
streamlit run streamlit_app_env.py
```

### Option 2: Test Locally
```bash
python test_local.py
```

### Option 3: HTML Frontend
```bash
cd frontend
python -m http.server 8000
```
Then open: http://localhost:8000

## Troubleshooting

### "No module named 'boto3'"
```bash
pip install boto3
```

### "No module named 'streamlit'"
```bash
pip install streamlit
```

### "No module named 'dotenv'"
```bash
pip install python-dotenv
```

### "Configuration errors: API_ENDPOINT is required"
Make sure you've filled in the `.env` file with your API endpoint.

### "Unable to locate credentials"
1. Check your `.env` file has AWS credentials
2. Or run `aws configure` to set up AWS CLI
3. Or set environment variables manually

## What's Installed?

After running `pip install -r requirements-all.txt`, you'll have:

- ✅ **boto3** - AWS SDK for Python
- ✅ **streamlit** - Web app framework
- ✅ **requests** - HTTP library
- ✅ **python-dotenv** - Environment variable management

## Next Steps

1. ✅ Packages installed
2. ✅ Environment configured
3. ✅ Configuration verified
4. 🚀 Run the app!

Choose your preferred method:
- **Streamlit App**: `streamlit run streamlit_app.py`
- **Local Test**: `python test_local.py`
- **HTML Frontend**: Open `frontend/index.html`

## Quick Reference

**Install everything:**
```bash
pip install -r requirements-all.txt
```

**Configure:**
Edit `.env` file with your credentials

**Verify:**
```bash
python config.py
```

**Run:**
```bash
streamlit run streamlit_app.py
```

Done! 🎉
