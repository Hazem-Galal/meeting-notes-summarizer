# Enable S3 Upload - 3 Simple Steps

## Why S3 Upload Isn't Working

The code is ready, but you need to configure AWS S3. Here's how:

---

## Step 1: Create S3 Bucket (1 minute)

### Option A: AWS Console (Easiest)
1. Go to: https://s3.console.aws.amazon.com/s3/
2. Click **"Create bucket"**
3. **Bucket name**: `meeting-summarizer-output-YOUR-ACCOUNT-ID`
   - Replace YOUR-ACCOUNT-ID with any unique number
   - Example: `meeting-summarizer-output-12345`
4. **Region**: Select `us-east-1`
5. Leave everything else as default
6. Click **"Create bucket"**

### Option B: AWS CLI
```bash
aws s3 mb s3://meeting-summarizer-output-12345 --region us-east-1
```

**✅ Checkpoint:** Bucket created? Write down the bucket name!

---

## Step 2: Update Lambda Environment Variables (1 minute)

1. Go to: https://console.aws.amazon.com/lambda/
2. Click on your function: **meeting-notes-summarizer**
3. Click **"Configuration"** tab
4. Click **"Environment variables"** in left sidebar
5. Click **"Edit"**
6. Add or update:
   - **Key**: `OUTPUT_BUCKET`
   - **Value**: `meeting-summarizer-output-12345` (your bucket name)
7. Click **"Save"**

**✅ Checkpoint:** Environment variable set?

---

## Step 3: Update IAM Policy (2 minutes)

1. Go to: https://console.aws.amazon.com/iam/
2. Click **"Roles"** in left sidebar
3. Search for: `MeetingSummarizerLambdaRole`
4. Click on the role
5. Click on the policy attached (should be `MeetingSummarizerPolicy`)
6. Click **"Edit policy"**
7. Click **"JSON"** tab
8. Find the S3 section (around line 20-30)
9. Update the `Resource` line:

**Change this:**
```json
"Resource": "arn:aws:s3:::YOUR-BUCKET-NAME/*"
```

**To this:**
```json
"Resource": "arn:aws:s3:::meeting-summarizer-output-12345/*"
```

10. Click **"Review policy"**
11. Click **"Save changes"**

**✅ Checkpoint:** IAM policy updated?

---

## Step 4: Test It! (30 seconds)

1. Open: http://localhost:8503
2. In the sidebar, check **"Save to S3"**
3. Enter a transcript (or click "Load Sample")
4. Click **"Generate Summary"**
5. Look for the success message - it should say:
   ```
   ✅ Summary generated successfully!
   
   💾 Saved to S3:
   - Transcript: transcripts/...
   - Summary: summaries/...
   ```

---

## Verify Files Were Uploaded

### Option A: AWS Console
1. Go to: https://s3.console.aws.amazon.com/s3/
2. Click on your bucket: `meeting-summarizer-output-12345`
3. You should see two folders:
   - `transcripts/` - Contains .txt files
   - `summaries/` - Contains .json files

### Option B: AWS CLI
```bash
aws s3 ls s3://meeting-summarizer-output-12345/ --recursive
```

---

## Troubleshooting

### "Access Denied" Error
- ✅ Check IAM policy has correct bucket name
- ✅ Verify bucket exists in us-east-1
- ✅ Ensure Lambda role has the policy attached

### No S3 Paths in Success Message
- ✅ Check Lambda environment variable `OUTPUT_BUCKET` is set
- ✅ Verify "Save to S3" checkbox is checked
- ✅ Check Lambda CloudWatch logs for errors

### Bucket Not Found
- ✅ Verify bucket name is correct (no typos)
- ✅ Check bucket is in us-east-1 region
- ✅ Create bucket if it doesn't exist

---

## Quick Commands Reference

**Create bucket:**
```bash
aws s3 mb s3://meeting-summarizer-output-12345 --region us-east-1
```

**List files:**
```bash
aws s3 ls s3://meeting-summarizer-output-12345/ --recursive
```

**Download a file:**
```bash
aws s3 cp s3://meeting-summarizer-output-12345/summaries/meeting_20260306.json ./
```

---

## That's It!

Once you complete these 3 steps, S3 upload will work automatically! 🎉

The checkbox in the app will save both the transcript and summary to your S3 bucket.

**Need help?** Check the detailed guide in `QUICK_S3_SETUP.md`
