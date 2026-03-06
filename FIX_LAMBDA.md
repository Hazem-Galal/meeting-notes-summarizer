# Fix: Lambda Returning "Hello from Lambda!"

Your Lambda function still has the default code. You need to replace it with the actual meeting summarizer code.

## Steps to Fix

### 1. Open Lambda Function
1. Go to AWS Console: https://console.aws.amazon.com/lambda
2. Click on your function (probably named `meeting-notes-summarizer` or similar)

### 2. Replace the Code
1. You'll see a code editor with something like:
```python
def lambda_handler(event, context):
    return {
        'statusCode': 200,
        'body': json.dumps('Hello from Lambda!')
    }
```

2. **DELETE ALL** of that code

3. Open the file `lambda_function.py` from this project

4. **Copy ALL** the code (it's about 200 lines)

5. **Paste** it into the Lambda code editor

6. Click the **"Deploy"** button (orange button at top)

7. Wait for "Successfully deployed" message

### 3. Test Again

Now run this in PowerShell:

```powershell
$body = '{"transcript": "Today we discussed API performance. Sarah will implement caching by Friday."}' 
Invoke-RestMethod -Uri "https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting" -Method Post -Body $body -ContentType "application/json" | ConvertTo-Json -Depth 10
```

You should now see a proper meeting summary instead of "Hello from Lambda!"

## Verify It Worked

The response should look like:
```json
{
  "status": "success",
  "meeting_summary": {
    "meeting_title": "...",
    "executive_summary": "...",
    "key_discussion_points": [...],
    ...
  }
}
```

## Still Not Working?

Check these:

1. **Environment Variables Set?**
   - Go to Lambda → Configuration → Environment variables
   - Should have: `BEDROCK_REGION` = `us-east-1`
   - Should have: `MODEL_ID` = `anthropic.claude-3-haiku-20240307-v1:0`

2. **IAM Role Has Permissions?**
   - Go to Lambda → Configuration → Permissions
   - Click on the role name
   - Should have policy with `bedrock:InvokeModel` permission

3. **Bedrock Access Enabled?**
   - Go to Bedrock console
   - Click "Model access"
   - Claude 3 Haiku should show "Access granted"

4. **Check CloudWatch Logs**
   - Go to Lambda → Monitor → View CloudWatch logs
   - Look for error messages
