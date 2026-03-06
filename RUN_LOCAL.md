# Run Locally - Fastest Way to Test

If you want to test the Lambda function on your computer without deploying to AWS:

## Prerequisites

1. Python 3.11+ installed
2. AWS account with credentials
3. Bedrock model access enabled

## Setup (One-time)

### 1. Install AWS CLI (if not installed)

Windows:
```powershell
# Download from: https://aws.amazon.com/cli/
# Or use: winget install Amazon.AWSCLI
```

Mac:
```bash
brew install awscli
```

Linux:
```bash
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

### 2. Configure AWS Credentials

```bash
aws configure
```

Enter:
- AWS Access Key ID: (from AWS Console → IAM → Users → Security credentials)
- AWS Secret Access Key: (from same place)
- Default region: `us-east-1`
- Default output format: `json`

### 3. Enable Bedrock Access

1. Go to AWS Console → Bedrock
2. Click "Model access" → "Manage model access"
3. Enable "Claude 3 Haiku"
4. Wait for "Access granted"

### 4. Install Python Dependencies

```bash
pip install boto3
```

## Run the Test

### Option A: Use the Test Script

```bash
python test_local.py
```

This will run two tests:
1. Basic meeting summary
2. Validation error test

### Option B: Test with Custom Transcript

Create a file `my_test.py`:

```python
import json
from lambda_function import lambda_handler

event = {
    "body": json.dumps({
        "transcript": "Your meeting transcript here..."
    })
}

response = lambda_handler(event, {})
print(json.dumps(json.loads(response['body']), indent=2))
```

Run it:
```bash
python my_test.py
```

### Option C: Interactive Python

```bash
python
```

Then:
```python
import json
from lambda_function import lambda_handler

# Test with your transcript
event = {
    "body": json.dumps({
        "transcript": "We discussed the new feature. John will implement it by Friday."
    })
}

response = lambda_handler(event, {})
result = json.loads(response['body'])
print(json.dumps(result, indent=2))
```

## Expected Output

```json
{
  "status": "success",
  "meeting_summary": {
    "meeting_title": "Meeting Summary",
    "executive_summary": "The team discussed implementing a new feature...",
    "key_discussion_points": [
      "New feature implementation"
    ],
    "decisions_made": [
      "Proceed with feature development"
    ],
    "action_items": [
      {
        "owner": "John",
        "task": "Implement new feature",
        "deadline": "Friday"
      }
    ],
    "risks_blockers": [],
    "follow_up_topics": []
  }
}
```

## Troubleshooting

### "No module named 'boto3'"
```bash
pip install boto3
```

### "Unable to locate credentials"
Run `aws configure` and enter your credentials.

### "Access Denied" to Bedrock
Enable model access in AWS Console → Bedrock → Model access.

### "Could not connect to the endpoint URL"
Check your AWS region is set to `us-east-1` or another region where Bedrock is available.

## Environment Variables (Optional)

Set these to customize behavior:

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

## Test with Sample Transcripts

```bash
python
```

```python
import json
from lambda_function import lambda_handler

# Read sample transcript
with open('sample_transcripts/weekly-sync.txt', 'r') as f:
    transcript = f.read()

event = {
    "body": json.dumps({
        "transcript": transcript
    })
}

response = lambda_handler(event, {})
print(json.dumps(json.loads(response['body']), indent=2))
```

## Next Steps

Once local testing works:
1. Deploy to AWS Lambda (see QUICKSTART.md)
2. Create API Gateway endpoint
3. Test via HTTP requests

Local testing is great for:
- Quick iterations on prompt engineering
- Testing different transcripts
- Debugging before deployment
- Development without AWS costs
