# Quick Start Guide - How to Run This App

## Option 1: Deploy to AWS (Recommended - 10 minutes)

This is the full production deployment.

### Step 1: Prerequisites
- AWS Account (free tier works)
- AWS Console access

### Step 2: Enable Bedrock Access (2 minutes)
1. Go to AWS Console → Search "Bedrock"
2. Click "Model access" in left sidebar
3. Click "Manage model access" button
4. Check the box for "Claude 3 Haiku"
5. Click "Request model access"
6. Wait for status to show "Access granted" (usually instant)

### Step 3: Create IAM Role (2 minutes)
1. Go to AWS Console → Search "IAM"
2. Click "Roles" → "Create role"
3. Select "AWS service" → "Lambda" → Click "Next"
4. Click "Create policy" (opens new tab)
5. Click "JSON" tab
6. Copy contents of `iam-policy.json` from this project
7. Replace `YOUR-BUCKET-NAME` with a unique name (or remove S3 section if not using)
8. Click "Next" → Name it `MeetingSummarizerPolicy` → "Create policy"
9. Back in role tab, refresh policies and search for `MeetingSummarizerPolicy`
10. Check the box → Click "Next"
11. Name the role: `MeetingSummarizerLambdaRole`
12. Click "Create role"

### Step 4: Create Lambda Function (3 minutes)
1. Go to AWS Console → Search "Lambda"
2. Click "Create function"
3. Choose "Author from scratch"
4. Settings:
   - Function name: `meeting-notes-summarizer`
   - Runtime: `Python 3.11`
   - Architecture: `x86_64`
   - Execution role: "Use an existing role" → Select `MeetingSummarizerLambdaRole`
5. Click "Create function"
6. In the code editor, delete all existing code
7. Copy ALL contents from `lambda_function.py` in this project
8. Paste into the Lambda code editor
9. Click "Deploy" button

### Step 5: Configure Lambda (1 minute)
1. Click "Configuration" tab → "Environment variables"
2. Click "Edit" → "Add environment variable"
3. Add these variables:
   - Key: `BEDROCK_REGION` Value: `us-east-1`
   - Key: `MODEL_ID` Value: `anthropic.claude-3-haiku-20240307-v1:0`
4. Click "Save"
5. Go to "General configuration" → "Edit"
6. Set Timeout to `1 minute`
7. Set Memory to `512 MB`
8. Click "Save"

### Step 6: Test Lambda (1 minute)
1. Click "Test" tab
2. Click "Create new event"
3. Event name: `test-meeting`
4. Copy contents from `event.json` in this project
5. Paste into the event JSON
6. Click "Save"
7. Click "Test" button
8. Wait 5-10 seconds
9. You should see "Execution result: succeeded" with a summary!

### Step 7: Create API Gateway (3 minutes)
1. Go to AWS Console → Search "API Gateway"
2. Click "Create API"
3. Choose "REST API" (not private) → Click "Build"
4. Settings:
   - Choose "New API"
   - API name: `MeetingSummarizerAPI`
   - Endpoint Type: `Regional`
5. Click "Create API"
6. Click "Actions" → "Create Resource"
   - Resource Name: `summarize-meeting`
   - Check "Enable API Gateway CORS"
   - Click "Create Resource"
7. With `/summarize-meeting` selected, click "Actions" → "Create Method"
8. Select "POST" from dropdown → Click checkmark
9. Setup:
   - Integration type: `Lambda Function`
   - Check "Use Lambda Proxy integration"
   - Lambda Function: `meeting-notes-summarizer`
   - Click "Save"
   - Click "OK" to grant permissions
10. Click "Actions" → "Deploy API"
    - Deployment stage: `[New Stage]`
    - Stage name: `prod`
    - Click "Deploy"
11. Copy the "Invoke URL" shown at top (looks like: `https://abc123.execute-api.us-east-1.amazonaws.com/prod`)

### Step 8: Test the API
Open terminal and run (replace YOUR-URL):

```bash
curl -X POST https://YOUR-URL/summarize-meeting \
  -H "Content-Type: application/json" \
  -d '{"transcript": "Today we discussed API performance. Sarah will implement caching by Friday. Mike raised concerns about database latency."}'
```

You should get a JSON response with the meeting summary!

---

## Option 2: Test Locally (5 minutes)

Test the Lambda function on your computer before deploying.

### Prerequisites
- Python 3.11+ installed
- AWS credentials configured
- Bedrock access enabled (see Step 2 above)

### Step 1: Install Dependencies
```bash
pip install boto3
```

### Step 2: Configure AWS Credentials
If not already done:
```bash
aws configure
```
Enter your AWS Access Key ID, Secret Access Key, and region (us-east-1).

### Step 3: Set Environment Variables
Windows (PowerShell):
```powershell
$env:BEDROCK_REGION="us-east-1"
$env:MODEL_ID="anthropic.claude-3-haiku-20240307-v1:0"
```

Mac/Linux:
```bash
export BEDROCK_REGION="us-east-1"
export MODEL_ID="anthropic.claude-3-haiku-20240307-v1:0"
```

### Step 4: Run Test Script
```bash
python test_local.py
```

This will test the Lambda function locally and show you the results!

---

## Troubleshooting

### "Access denied" error
- Make sure you enabled Bedrock model access (Step 2)
- Verify IAM role has `bedrock:InvokeModel` permission

### "Model not found" error
- Check MODEL_ID is correct: `anthropic.claude-3-haiku-20240307-v1:0`
- Verify Bedrock is available in your region (use us-east-1)

### Lambda timeout
- Increase timeout in Lambda Configuration → General configuration
- Current setting should be 1 minute

### "Invalid JSON" error
- Make sure your curl command has proper JSON formatting
- Check quotes are not converted to smart quotes

### Can't find IAM role
- Make sure you created the role in Step 3
- Refresh the role dropdown in Lambda creation

---

## What's Next?

Once it's working:

1. **Try different transcripts**: Use examples in `sample_transcripts/` folder
2. **Test all scenarios**: Run `curl-examples.sh` (update API URL first)
3. **Add S3 storage**: Create S3 bucket and update environment variables
4. **Monitor**: Check CloudWatch logs in AWS Console
5. **Customize**: Modify the prompt in `lambda_function.py` for different summary styles

---

## Cost Estimate

Testing and light usage:
- First 1 million Lambda requests: FREE (AWS Free Tier)
- First 1 million API Gateway requests: FREE (first 12 months)
- Bedrock: ~$0.0015 per request (pay as you go)

**Total for 100 test requests: ~$0.15**

---

## Need Help?

- Check `README.md` for detailed documentation
- See `DEPLOYMENT.md` for step-by-step deployment
- Review `ARCHITECTURE.md` to understand how it works
- Read `INTERVIEW_GUIDE.md` for technical deep-dive

## Quick Reference

**Test in Lambda Console**: Use `event.json`
**Test via API**: Use `curl-examples.sh` (update URL)
**Test locally**: Run `python test_local.py`
