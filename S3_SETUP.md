# S3 Storage Setup Guide

## Overview

The app now supports saving meeting transcripts and summaries to Amazon S3 for long-term storage and audit trails.

## Step 1: Create S3 Bucket

### Via AWS Console

1. Go to AWS Console → S3
2. Click "Create bucket"
3. Settings:
   - **Bucket name**: `meeting-summarizer-output-YOUR-ACCOUNT-ID`
   - **Region**: `us-east-1` (same as Lambda)
   - **Block Public Access**: Keep all enabled (recommended)
   - **Versioning**: Enable (optional, for backup)
   - **Encryption**: Enable (recommended)
4. Click "Create bucket"

### Via AWS CLI

```bash
aws s3 mb s3://meeting-summarizer-output-YOUR-ACCOUNT-ID --region us-east-1
```

## Step 2: Update IAM Policy

Your Lambda function needs S3 write permissions.

1. Go to IAM Console → Roles
2. Find your Lambda role: `MeetingSummarizerLambdaRole`
3. Click on the policy attached
4. Edit the policy
5. Update the S3 section with your bucket name:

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

6. Save changes

## Step 3: Configure Lambda Environment Variables

1. Go to Lambda Console → Your function
2. Configuration → Environment variables
3. Add or update:
   - `OUTPUT_BUCKET` = `meeting-summarizer-output-YOUR-ACCOUNT-ID`
   - `STORE_RESULTS` = `true` (to always save) or `false` (to save only when requested)
4. Save

## Step 4: Update Local .env File

Edit your `.env` file:

```env
# S3 Configuration
OUTPUT_BUCKET=meeting-summarizer-output-YOUR-ACCOUNT-ID
STORE_RESULTS=false
```

Set `STORE_RESULTS=true` to always save, or `false` to save only when checkbox is checked.

## Step 5: Test S3 Storage

### Test via Streamlit App

1. Run: `streamlit run streamlit_app.py`
2. Check the "Save to S3" checkbox in sidebar
3. Generate a summary
4. You should see S3 paths in the success message

### Test via API

```powershell
$body = @{
    transcript = "Test meeting"
    save_to_s3 = $true
} | ConvertTo-Json

Invoke-RestMethod -Uri "YOUR-API-ENDPOINT" -Method Post -Body $body -ContentType "application/json"
```

### Test via HTML Frontend

1. Open `frontend/index.html`
2. Check "Save to S3" checkbox
3. Generate summary
4. S3 paths will appear below the summary

## S3 Folder Structure

```
meeting-summarizer-output-YOUR-ACCOUNT-ID/
├── transcripts/
│   ├── Weekly_Engineering_Sync_20260306_143022.txt
│   ├── Product_Planning_20260306_150145.txt
│   └── ...
└── summaries/
    ├── Weekly_Engineering_Sync_20260306_143022.json
    ├── Product_Planning_20260306_150145.json
    └── ...
```

## File Naming Convention

- Format: `{meeting_title}_{timestamp}.{ext}`
- Timestamp: `YYYYMMDD_HHMMSS` (UTC)
- Special characters in title are replaced with underscores
- Title is truncated to 50 characters

## Verify Files in S3

### Via AWS Console

1. Go to S3 Console
2. Click your bucket
3. Browse `transcripts/` and `summaries/` folders

### Via AWS CLI

```bash
# List all files
aws s3 ls s3://meeting-summarizer-output-YOUR-ACCOUNT-ID/ --recursive

# Download a file
aws s3 cp s3://meeting-summarizer-output-YOUR-ACCOUNT-ID/summaries/meeting_20260306_143022.json ./
```

## Cost Estimation

S3 storage is very cheap:

- **Storage**: $0.023 per GB/month
- **PUT requests**: $0.005 per 1,000 requests
- **GET requests**: $0.0004 per 1,000 requests

Example: 1,000 meetings/month
- Average 5KB transcript + 2KB summary = 7KB per meeting
- Total: 7MB/month
- Cost: ~$0.0002/month for storage + $0.01 for requests = **$0.01/month**

## Security Best Practices

1. **Encryption**: Enable S3 bucket encryption
2. **Versioning**: Enable for backup/recovery
3. **Lifecycle**: Set up lifecycle rules to archive old files
4. **Access Logs**: Enable S3 access logging
5. **IAM**: Use least-privilege permissions

## Lifecycle Policy (Optional)

Archive old files to save costs:

1. Go to S3 bucket → Management → Lifecycle rules
2. Create rule:
   - Move to Glacier after 90 days
   - Delete after 365 days

## Troubleshooting

### "Access Denied" error
- Check IAM policy has S3 permissions
- Verify bucket name matches in policy and environment variable
- Ensure bucket exists in the same region

### Files not appearing
- Check Lambda CloudWatch logs for errors
- Verify `OUTPUT_BUCKET` environment variable is set
- Confirm `STORE_RESULTS=true` or checkbox is checked

### "Bucket does not exist"
- Verify bucket name is correct
- Check bucket is in the same region as Lambda
- Create bucket if missing

## Advanced: Enable Versioning

```bash
aws s3api put-bucket-versioning \
  --bucket meeting-summarizer-output-YOUR-ACCOUNT-ID \
  --versioning-configuration Status=Enabled
```

## Advanced: Enable Encryption

```bash
aws s3api put-bucket-encryption \
  --bucket meeting-summarizer-output-YOUR-ACCOUNT-ID \
  --server-side-encryption-configuration '{
    "Rules": [{
      "ApplyServerSideEncryptionByDefault": {
        "SSEAlgorithm": "AES256"
      }
    }]
  }'
```

## Summary

✅ Create S3 bucket
✅ Update IAM policy
✅ Set Lambda environment variables
✅ Update .env file
✅ Test with checkbox enabled

Your summaries are now safely stored in S3! 💾
