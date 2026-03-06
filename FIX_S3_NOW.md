# Fix S3 Upload - Your Specific Issue

## 🔍 Diagnosis Result:
- ✅ Bucket exists: `hgalal1978`
- ✅ API is working
- ✅ Checkbox is checked
- ❌ **Lambda is NOT saving to S3**

## 🎯 The Problem:
Lambda environment variable `OUTPUT_BUCKET` is either:
1. Not set at all, OR
2. Set incorrectly, OR
3. Lambda code needs to be redeployed

## ✅ Solution (2 minutes):

### Step 1: Set Lambda Environment Variable

1. Go to: https://console.aws.amazon.com/lambda/
2. Click on: **meeting-notes-summarizer**
3. Click **"Configuration"** tab
4. Click **"Environment variables"** in left menu
5. Click **"Edit"**
6. Look for `OUTPUT_BUCKET`:
   - If it exists, click "Edit" and change value to: `hgalal1978`
   - If it doesn't exist, click "Add environment variable":
     - **Key**: `OUTPUT_BUCKET`
     - **Value**: `hgalal1978`
7. Click **"Save"**

### Step 2: Update IAM Policy

1. Go to: https://console.aws.amazon.com/iam/
2. Click **"Roles"**
3. Search for: `MeetingSummarizerLambdaRole`
4. Click on the role
5. Click on the policy (should be `MeetingSummarizerPolicy` or similar)
6. Click **"Edit policy"**
7. Click **"JSON"** tab
8. Find the S3 section and update it to:

```json
{
  "Sid": "S3StoragePermissions",
  "Effect": "Allow",
  "Action": [
    "s3:PutObject",
    "s3:GetObject"
  ],
  "Resource": "arn:aws:s3:::hgalal1978/*"
}
```

9. Click **"Review policy"**
10. Click **"Save changes"**

### Step 3: Redeploy Lambda (Important!)

1. Go back to Lambda: https://console.aws.amazon.com/lambda/
2. Click on: **meeting-notes-summarizer**
3. Click **"Code"** tab
4. Make a tiny change (add a space somewhere) or just click **"Deploy"**
5. Wait for "Successfully deployed" message

### Step 4: Test Again

Run this command:
```bash
python diagnose_s3.py
```

You should now see:
```
✅ S3 STORAGE INFO FOUND!
📄 Transcript Key: transcripts/...
📊 Summary Key: summaries/...
```

## 🔍 Verify Files in S3

```bash
aws s3 ls s3://hgalal1978/ --recursive
```

You should see files in:
- `transcripts/` folder
- `summaries/` folder

## 📱 Test in App

1. Open: http://localhost:8503
2. Check "Save to S3" in sidebar
3. Generate a summary
4. You should see:
   ```
   ✅ Summary generated successfully!
   
   💾 Saved to S3:
   - Transcript: transcripts/S3_Diagnostic_Test_20260306_143022.txt
   - Summary: summaries/S3_Diagnostic_Test_20260306_143022.json
   ```

## ⚠️ Still Not Working?

Check CloudWatch Logs for errors:
1. Go to: https://console.aws.amazon.com/cloudwatch/
2. Click **"Logs"** → **"Log groups"**
3. Find: `/aws/lambda/meeting-notes-summarizer`
4. Click on the latest log stream
5. Look for errors mentioning S3 or permissions

Common errors:
- "Access Denied" → IAM policy issue
- "Bucket does not exist" → Wrong bucket name
- "No such key" → Environment variable not set

## 📞 Need More Help?

Run the diagnostic again after making changes:
```bash
python diagnose_s3.py
```

It will tell you exactly what's wrong!
