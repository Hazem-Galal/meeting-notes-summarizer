# Meeting Notes Summarization with AWS Bedrock

[![AWS](https://img.shields.io/badge/AWS-Bedrock-orange)](https://aws.amazon.com/bedrock/)
[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28-red)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

A complete serverless AI application that automatically transforms meeting transcripts into structured, actionable summaries using AWS Bedrock foundation models. Includes both backend API and beautiful web frontends.

## 🎯 Business Use Case

Organizations conduct numerous meetings daily, but manually documenting key points, decisions, and action items is time-consuming and error-prone. This application automates the process by leveraging generative AI to transform raw meeting text into professional, structured summaries with actionable insights.

## 🖥️ Frontend Options

This project includes TWO frontend options:

### 1. Streamlit App (Recommended) ⭐
- **Beautiful, modern UI** with gradient design
- **Fully responsive** - works perfectly on PC and mobile
- **Easy to run**: Just 2 commands
- **Built-in features**: Export, copy, sample loader
- **Deploy online for free** on Streamlit Cloud

**Quick Start:**
```bash
pip install streamlit requests
streamlit run streamlit_app.py
```

See [RUN_STREAMLIT.md](RUN_STREAMLIT.md) for details.

### 2. HTML/CSS/JavaScript App
- **Pure frontend** - no Python needed
- **Responsive design** for all devices
- **Modern UI** with animations
- **Easy deployment** to any web host

**Quick Start:**
Open `frontend/index.html` in your browser or serve with:
```bash
cd frontend
python -m http.server 8000
```

Then open: `http://localhost:8000`

## 🏗️ Architecture

```
User Request
    ↓
API Gateway (POST /summarize-meeting)
    ↓
AWS Lambda (Python 3.11)
    ↓
Amazon Bedrock (Claude 3 Haiku)
    ↓
[Optional] Amazon S3 Storage
    ↓
Structured JSON Response
```

### Components

- **Amazon API Gateway**: REST API endpoint for receiving meeting transcripts
- **AWS Lambda**: Serverless compute for processing and orchestration
- **Amazon Bedrock**: Foundation models for AI-powered summarization
- **Amazon S3**: Optional storage for transcripts and summaries
- **Amazon CloudWatch**: Logging and monitoring

## ✨ Features

### Input Support
- Plain text meeting transcripts
- Pasted meeting notes
- JSON API requests

### Generated Output
- **Meeting Title**: Auto-generated or user-provided
- **Executive Summary**: Concise 2-3 sentence overview
- **Key Discussion Points**: Main topics covered
- **Decisions Made**: Conclusions and agreements reached
- **Action Items**: Tasks with owners and deadlines
- **Risks/Blockers**: Identified concerns
- **Follow-up Topics**: Items requiring future discussion

### Technical Capabilities
- Configurable Bedrock models via environment variables
- Optional S3 storage for audit trails
- Error handling and input validation
- CORS-enabled for web integration
- Production-ready logging

## 📋 Prerequisites

- AWS Account with appropriate permissions
- AWS CLI configured (optional, for deployment)
- Python 3.11+ (for local testing)
- Access to Amazon Bedrock models in your region

## 📁 Project Structure

```
meeting-notes-summarizer/
├── lambda_function.py          # AWS Lambda backend code
├── streamlit_app.py           # Streamlit web app (recommended)
├── requirements.txt           # Lambda dependencies
├── requirements-streamlit.txt # Streamlit dependencies
├── iam-policy.json           # IAM permissions
├── event.json                # Lambda test event
├── frontend/                 # HTML/CSS/JS web app
│   ├── index.html
│   ├── app.js
│   └── styles.css
├── sample_transcripts/       # Example meeting notes
│   ├── weekly-sync.txt
│   └── product-planning.txt
├── test_local.py            # Local testing script
├── test-api-simple.ps1      # PowerShell API test
├── test-api.ps1             # Full PowerShell test suite
├── README.md                # This file
├── QUICKSTART.md            # Fast deployment guide
├── RUN_STREAMLIT.md         # Streamlit app guide
├── RUN_LOCAL.md             # Local testing guide
├── DEPLOYMENT.md            # Detailed deployment
├── ARCHITECTURE.md          # System architecture
├── ENHANCEMENTS.md          # Future features
├── INTERVIEW_GUIDE.md       # Interview prep
└── TEST_COMMANDS.md         # Testing commands
```

## 🚀 Quick Start Options

### Option 1: Run Streamlit App (Fastest)
```bash
# Install dependencies
pip install streamlit requests

# Run the app
streamlit run streamlit_app.py
```
Opens at `http://localhost:8501` - works on PC and mobile!

### Option 2: Deploy Full Backend + Frontend
Follow the deployment guide below for production setup.

### Option 3: Test Locally
```bash
pip install boto3
python test_local.py
```

## 🚀 Backend Deployment Guide

### Step 1: Enable Bedrock Model Access

1. Navigate to Amazon Bedrock console
2. Go to "Model access" in the left sidebar
3. Click "Manage model access"
4. Enable access to **Anthropic Claude 3 Haiku**
5. Wait for access to be granted (usually instant)

### Step 2: Create IAM Role for Lambda

1. Go to IAM Console → Roles → Create Role
2. Select "AWS Service" → "Lambda"
3. Click "Next"
4. Create a custom policy using `iam-policy.json` (update bucket name if using S3)
5. Name the role: `MeetingSummarizerLambdaRole`
6. Create the role

### Step 3: Create S3 Bucket (Optional)

If you want to store transcripts and summaries:

```bash
aws s3 mb s3://meeting-summarizer-output-YOUR-ACCOUNT-ID
```

### Step 4: Create Lambda Function

1. Go to AWS Lambda Console
2. Click "Create function"
3. Choose "Author from scratch"
4. Configuration:
   - **Function name**: `meeting-notes-summarizer`
   - **Runtime**: Python 3.11
   - **Architecture**: x86_64
   - **Execution role**: Use existing role → `MeetingSummarizerLambdaRole`
5. Click "Create function"

### Step 5: Deploy Lambda Code

1. Copy the contents of `lambda_function.py`
2. In Lambda console, paste into the code editor
3. Click "Deploy"

### Step 6: Configure Environment Variables

In Lambda Configuration → Environment variables, add:

| Key | Value | Description |
|-----|-------|-------------|
| `BEDROCK_REGION` | `us-east-1` | AWS region for Bedrock |
| `MODEL_ID` | `anthropic.claude-3-haiku-20240307-v1:0` | Bedrock model identifier |
| `OUTPUT_BUCKET` | `meeting-summarizer-output-YOUR-ACCOUNT-ID` | S3 bucket (optional) |
| `STORE_RESULTS` | `true` | Enable S3 storage (optional) |

### Step 7: Adjust Lambda Settings

1. Go to Configuration → General configuration
2. Set:
   - **Memory**: 512 MB
   - **Timeout**: 1 minute
3. Save changes

### Step 8: Create API Gateway

1. Go to API Gateway Console
2. Click "Create API" → "REST API" → "Build"
3. Configuration:
   - **API name**: `MeetingSummarizerAPI`
   - **Endpoint Type**: Regional
4. Create API

### Step 9: Configure API Gateway

1. Click "Actions" → "Create Resource"
   - **Resource Name**: `summarize-meeting`
   - Enable CORS
2. Click "Actions" → "Create Method" → "POST"
3. Setup:
   - **Integration type**: Lambda Function
   - **Lambda Function**: `meeting-notes-summarizer`
   - Save and confirm permissions
4. Click "Actions" → "Deploy API"
   - **Stage name**: `prod`
5. Note the "Invoke URL"

## 🧪 Testing

### Test with Streamlit App (Easiest)
```bash
streamlit run streamlit_app.py
```
Use the web interface to test - includes sample transcript!

### Test in Lambda Console

1. Go to Lambda function
2. Click "Test" tab
3. Create new test event using `event.json`
4. Click "Test"
5. Verify successful execution

### Test via API (Windows PowerShell)

```powershell
$body = '{"transcript": "Today we discussed API performance. Sarah will implement caching by Friday."}'
Invoke-RestMethod -Uri "https://YOUR-API-ID.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting" -Method Post -Body $body -ContentType "application/json" | ConvertTo-Json -Depth 10
```

Or run the test script:
```powershell
.\test-api-simple.ps1
```

### Test via API (Mac/Linux)

```bash
curl -X POST https://YOUR-API-ID.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting \
  -H "Content-Type: application/json" \
  -d '{
    "meeting_title": "Weekly Engineering Sync",
    "transcript": "Today we discussed the migration to AWS Bedrock for our AI workloads. The team raised concerns about API Gateway latency issues. Sarah proposed implementing Redis caching to improve performance. We decided to proceed with a Redis proof of concept next sprint. DevOps will configure the test environment. Backend team needs to measure current API Gateway latency under load this week."
  }'
```

### Expected Response

```json
{
  "status": "success",
  "meeting_summary": {
    "meeting_title": "Weekly Engineering Sync",
    "executive_summary": "The team discussed migrating to AWS Bedrock for AI workloads and addressed API Gateway latency concerns by proposing Redis caching implementation.",
    "key_discussion_points": [
      "Migration to AWS Bedrock for AI workloads",
      "API Gateway latency issues",
      "Redis caching proposal for performance improvement"
    ],
    "decisions_made": [
      "Proceed with Redis proof of concept next sprint"
    ],
    "action_items": [
      {
        "owner": "DevOps",
        "task": "Configure Redis caching test environment",
        "deadline": "Next sprint"
      },
      {
        "owner": "Backend team",
        "task": "Measure API Gateway latency under load",
        "deadline": "This week"
      }
    ],
    "risks_blockers": [
      "Current API performance baseline unclear"
    ],
    "follow_up_topics": [
      "Review Redis caching results",
      "Confirm Bedrock model selection for summarization prototype"
    ]
  }
}
```

## 💰 Cost Estimation

Approximate costs per 1,000 requests:

- **Lambda**: ~$0.20 (512MB, 10s avg execution)
- **API Gateway**: ~$3.50
- **Bedrock (Claude 3 Haiku)**: ~$0.25 (input) + ~$1.25 (output)
- **S3**: Negligible (~$0.01)

**Total**: ~$5.21 per 1,000 requests

## 🔒 Security Best Practices

- IAM roles follow least-privilege principle
- API Gateway can be secured with API keys or AWS IAM authorization
- S3 bucket should have encryption enabled
- CloudWatch logs for audit trails
- No hardcoded credentials in code

## 🎨 Using the Frontends

### Streamlit App Features
- ✅ Beautiful gradient UI
- ✅ Real-time character counter
- ✅ Sample transcript loader
- ✅ Export to JSON/Text
- ✅ Copy to clipboard
- ✅ Mobile responsive
- ✅ Statistics sidebar
- ✅ Error handling

**Access from Mobile:**
1. Run on PC: `streamlit run streamlit_app.py`
2. Find PC IP: `ipconfig` (Windows) or `ifconfig` (Mac/Linux)
3. On phone: `http://YOUR-PC-IP:8501`

**Deploy Online (Free):**
1. Push to GitHub
2. Go to https://share.streamlit.io
3. Connect repo and deploy
4. Get public URL: `https://your-app.streamlit.app`

### HTML Frontend Features
- ✅ Pure JavaScript - no backend needed
- ✅ Modern animations
- ✅ Responsive design
- ✅ Export functionality
- ✅ Works offline (after loading)

**Run Locally:**
```bash
cd frontend
python -m http.server 8000
# Open http://localhost:8000
```

**Deploy to Web:**
- Upload `frontend/` folder to any web host
- Works on GitHub Pages, Netlify, Vercel, etc.
- Update API endpoint in `app.js`

## 🚀 Future Enhancements

See [ENHANCEMENTS.md](ENHANCEMENTS.md) for detailed roadmap including:

- [ ] PDF text extraction support
- [ ] Audio transcription with Amazon Transcribe
- [ ] Speaker identification and attribution
- [ ] Sentiment analysis
- [ ] Keyword extraction and tagging
- [ ] Email notifications via Amazon SES
- [ ] Multi-language support
- [ ] Meeting comparison and trend analysis
- [ ] Integration with calendar systems
- [ ] Mobile native apps (iOS/Android)
- [ ] Streaming responses for large transcripts

## 📊 Monitoring

View logs in CloudWatch:
1. Go to CloudWatch Console
2. Navigate to Log Groups
3. Find `/aws/lambda/meeting-notes-summarizer`
4. View execution logs and errors

## 🐛 Troubleshooting

### "Access denied" error
- Verify Bedrock model access is enabled in your region
- Check IAM role has `bedrock:InvokeModel` permission

### "Model not found" error
- Confirm `MODEL_ID` environment variable is correct
- Verify model is available in your `BEDROCK_REGION`

### Timeout errors
- Increase Lambda timeout (Configuration → General)
- Consider using streaming for large transcripts

### S3 storage not working
- Verify `OUTPUT_BUCKET` exists and is accessible
- Check IAM role has S3 write permissions
- Ensure bucket name in IAM policy matches actual bucket

## 📚 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Fast 10-minute deployment
- **[RUN_STREAMLIT.md](RUN_STREAMLIT.md)** - Streamlit app guide
- **[RUN_LOCAL.md](RUN_LOCAL.md)** - Local testing without AWS
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Detailed deployment steps
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System design and architecture
- **[ENHANCEMENTS.md](ENHANCEMENTS.md)** - 20+ future feature ideas
- **[INTERVIEW_GUIDE.md](INTERVIEW_GUIDE.md)** - Technical interview prep
- **[TEST_COMMANDS.md](TEST_COMMANDS.md)** - Testing reference

## 📚 Additional Resources

- [Amazon Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)
- [AWS Lambda Python Guide](https://docs.aws.amazon.com/lambda/latest/dg/lambda-python.html)
- [API Gateway REST API Tutorial](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-create-api-as-simple-proxy-for-lambda.html)
- [Streamlit Documentation](https://docs.streamlit.io/)

## 🎥 Demo

### Streamlit App
![Streamlit Demo](https://via.placeholder.com/800x400?text=Streamlit+App+Demo)

### HTML Frontend
![HTML Demo](https://via.placeholder.com/800x400?text=HTML+Frontend+Demo)

## 👨‍💻 Portfolio Highlights

This project demonstrates:
- ✅ AWS serverless architecture design
- ✅ Amazon Bedrock AI integration
- ✅ Prompt engineering for business use cases
- ✅ Production-ready Python development
- ✅ Full-stack web development (backend + frontend)
- ✅ Responsive UI design (mobile + desktop)
- ✅ RESTful API design
- ✅ Cloud AI application development
- ✅ Comprehensive documentation
- ✅ Testing and deployment automation

## 📄 License

MIT License - feel free to use this project for learning and portfolio purposes.

---

## 🌟 Key Features Summary

**Backend (AWS)**
- Serverless Lambda function
- AWS Bedrock (Claude 3 Haiku) integration
- API Gateway REST endpoint
- Optional S3 storage
- CloudWatch monitoring
- Production-ready error handling

**Frontend (Streamlit)**
- Beautiful, modern UI
- Real-time validation
- Export to JSON/Text
- Mobile responsive
- Sample data loader
- Statistics dashboard

**Frontend (HTML/JS)**
- Pure JavaScript
- No dependencies
- Offline capable
- Modern animations
- Easy deployment

**Portfolio Highlights:**
- Real-world business problem solving
- Full-stack implementation (backend + frontend)
- Serverless architecture
- AI/ML integration with AWS Bedrock
- Production-ready code with error handling
- Comprehensive documentation
- Cost-conscious design
- Security best practices
- Mobile-first responsive design
