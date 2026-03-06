# Quick Deployment Guide

## Prerequisites Checklist
- [ ] AWS Account with admin access
- [ ] AWS CLI installed and configured (optional)
- [ ] Bedrock model access enabled

## 5-Minute Setup

### 1. Enable Bedrock Access
```
AWS Console → Bedrock → Model access → Enable Claude 3 Haiku
```

### 2. Create IAM Role
```
IAM → Roles → Create → Lambda
Attach policy from iam-policy.json
Name: MeetingSummarizerLambdaRole
```

### 3. Create Lambda Function
```
Lambda → Create function
Name: meeting-notes-summarizer
Runtime: Python 3.11
Role: MeetingSummarizerLambdaRole
```

### 4. Deploy Code
Copy `lambda_function.py` content into Lambda code editor and deploy.

### 5. Set Environment Variables
```
BEDROCK_REGION=us-east-1
MODEL_ID=anthropic.claude-3-haiku-20240307-v1:0
```

### 6. Create API Gateway
```
API Gateway → REST API → Create
Resource: /summarize-meeting
Method: POST → Lambda integration
Deploy to stage: prod
```

### 7. Test
Use the curl command from README.md with your API endpoint.

## Verification Steps
1. Test Lambda with event.json
2. Check CloudWatch logs
3. Test API Gateway endpoint
4. Verify response structure

Done! Your meeting summarizer is live.
