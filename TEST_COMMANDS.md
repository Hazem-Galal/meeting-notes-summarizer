# Simple Test Commands for Windows PowerShell

## ✅ Working Command (Use This)

Copy and paste this entire block into PowerShell:

```powershell
$body = '{"transcript": "Today we discussed API performance. Sarah will implement caching by Friday. Mike raised concerns about database latency."}'
Invoke-RestMethod -Uri "https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting" -Method Post -Body $body -ContentType "application/json" | ConvertTo-Json -Depth 10
```

## Test with Sample Transcript

```powershell
$body = '{"meeting_title": "Weekly Sync", "transcript": "Today we discussed the migration to AWS Bedrock for our AI workloads. The team raised concerns about API Gateway latency issues. Sarah proposed implementing Redis caching to improve performance. We decided to proceed with a Redis proof of concept next sprint. DevOps will configure the test environment by next week."}'
Invoke-RestMethod -Uri "https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting" -Method Post -Body $body -ContentType "application/json" | ConvertTo-Json -Depth 10
```

## Test with File

```powershell
$transcript = Get-Content "sample_transcripts\weekly-sync.txt" -Raw
$body = @{transcript = $transcript} | ConvertTo-Json
Invoke-RestMethod -Uri "https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting" -Method Post -Body $body -ContentType "application/json" | ConvertTo-Json -Depth 10
```

## Run the Simple Test Script

```powershell
.\test-api-simple.ps1
```

## ❌ Don't Use These (Linux/Mac Only)

These will NOT work in Windows PowerShell:
```bash
# DON'T USE - This is for Linux/Mac
curl -X POST https://... -H "Content-Type: application/json" -d '...'
```

## Expected Output

You should see something like:
```json
{
  "status": "success",
  "meeting_summary": {
    "meeting_title": "...",
    "executive_summary": "...",
    "key_discussion_points": [...],
    "decisions_made": [...],
    "action_items": [
      {
        "owner": "Sarah",
        "task": "Implement caching",
        "deadline": "Friday"
      }
    ],
    "risks_blockers": [...],
    "follow_up_topics": [...]
  }
}
```

## Troubleshooting

### If you see "Hello from Lambda!"
Your Lambda code wasn't updated. See FIX_LAMBDA.md

### If you see "Access Denied"
Check Bedrock model access is enabled in AWS Console

### If you see "Model not found"
Check environment variables in Lambda Configuration

### If nothing happens
The request might be timing out. Check CloudWatch logs in AWS Console.
