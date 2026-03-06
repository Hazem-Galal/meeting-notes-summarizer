# Quick S3 Setup - 5 Minutes

## Step 1: Create S3 Bucket (2 minutes)

### Via AWS Console:
1. Go to: https://s3.console.aws.amazon.com/s3/
2. Click "Create bucket"
3. **Bucket name**: `meeting-summarizer-output-YOUR-ACCOUNT-ID`
   - Replace YOUR-ACCOUNT-ID with your AWS account number
   - Example: `meeting-summarizer-output-123456789`
4. **Region**: `us-east-1` (same as your Lambda)
5. Leave other settings as default
6. Click "Create bucket"

### Via AWS CLI:
```bash
aws s3 mb s3://meeting-summarizer-output-YOUR-ACCOUNT-ID --region us-east-1
```

## Step 2: Update Lambda IAM Policy (2 minutes)

1. Go to: https://console.aws.amazon.com/iam/
2. Click "Roles" in left sidebar
3. Search for: `MeetingSummarizerLambdaRole`
4. Click on the role
5. Click on the policy attached (should be `MeetingSummarizerPolicy`)
6. Click "Edit policy"
7. Find the S3 section and update the bucket name:

```json
{
  "Sid": "S3StoragePermissions",
  "Effect": "Allow",
  "Action": [
    "s3:PutObject",
    "s3:GetObject"
  ],
  "Resource": "arn:aws:s3:::meeting-summarizer-output-YOUR-ACCOUNT-ID/*"
}
```

8. Click "Review policy" → "Save changes"

## Step 3: Update Lambda Environment Variables (1 minute)

1. Go to: https://console.aws.amazon.com/lambda/
2. Click on your function: `meeting-notes-summarizer`
3. Click "Configuration" tab
4. Click "Environment variables" in left sidebar
5. Click "Edit"
6. Add or update these variables:
   - **Key**: `OUTPUT_BUCKET`
   - **Value**: `meeting-summarizer-output-YOUR-ACCOUNT-ID`
   
   - **Key**: `STORE_RESULTS`
   - **Value**: `false` (will save only when checkbox is checked)
7. Click "Save"

## Step 4: Test S3 Save

### Test via Streamlit:
1. Open: http://localhost:8503
2. In sidebar, check "Save to S3"
3. Enter a transcript
4. Click "Generate Summary"
5. You should see S3 paths in the success message!

### Test via HTML Frontend:
1. Open: http://localhost:8000
2. Check "Save transcript and summary to S3"
3. Enter a transcript
4. Click "Generate Summary"
5. You should see a yellow S3 storage card with file paths!

## Step 5: Verify Files in S3

1. Go to: https://s3.console.aws.amazon.com/s3/
2. Click on your bucket: `meeting-summarizer-output-YOUR-ACCOUNT-ID`
3. You should see two folders:
   - `transcripts/` - Contains .txt files
   - `summaries/` - Contains .json files

## Troubleshooting

### "Access Denied" Error
- Check IAM policy has correct bucket name
- Verify bucket exists in us-east-1 region
- Ensure Lambda role has the policy attached

### Files Not Appearing
- Check Lambda CloudWatch logs for errors
- Verify OUTPUT_BUCKET environment variable is set
- Confirm checkbox is checked when generating summary

### "Bucket does not exist"
- Verify bucket name matches exactly
- Check bucket is in us-east-1 region
- Create bucket if missing

## Quick Test Command

Test if Lambda can access S3:

```bash
aws s3 ls s3://meeting-summarizer-output-YOUR-ACCOUNT-ID/
```

Should return empty (no error) if bucket is accessible.

## What Gets Saved?

When you check "Save to S3":
- **Transcript**: `transcripts/Meeting_Title_20260306_143022.txt`
- **Summary**: `summaries/Meeting_Title_20260306_143022.json`

File naming: `{title}_{timestamp}.{ext}`

## Cost

S3 storage is very cheap:
- **Storage**: $0.023 per GB/month
- **Requests**: $0.005 per 1,000 PUT requests

Example: 1,000 meetings = ~$0.01/month

## Done!

Your S3 save functionality is now active! ✅

Just check the "Save to S3" checkbox when generating summaries.
