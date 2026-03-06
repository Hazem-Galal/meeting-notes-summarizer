# Quick S3 Setup Script for Meeting Summarizer
# This script helps you set up S3 storage

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Meeting Summarizer - S3 Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Get AWS Account ID
Write-Host "Step 1: Get your AWS Account ID" -ForegroundColor Yellow
Write-Host "Run this command to get your AWS Account ID:" -ForegroundColor White
Write-Host "aws sts get-caller-identity --query Account --output text" -ForegroundColor Green
Write-Host ""
$accountId = Read-Host "Enter your AWS Account ID (or press Enter to skip)"

if ($accountId) {
    $bucketName = "meeting-summarizer-output-$accountId"
    Write-Host "Your bucket name will be: $bucketName" -ForegroundColor Green
} else {
    Write-Host "Skipping automatic bucket name generation" -ForegroundColor Yellow
    $bucketName = Read-Host "Enter your desired bucket name"
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Step 2: Create S3 Bucket" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Run this command in AWS CLI:" -ForegroundColor White
Write-Host "aws s3 mb s3://$bucketName --region us-east-1" -ForegroundColor Green
Write-Host ""
$created = Read-Host "Have you created the bucket? (y/n)"

if ($created -eq "y") {
    Write-Host "✅ Great! Bucket created." -ForegroundColor Green
} else {
    Write-Host "⚠️  Please create the bucket first, then run this script again." -ForegroundColor Yellow
    exit
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Step 3: Update Lambda Environment Variables" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Go to AWS Lambda Console:" -ForegroundColor White
Write-Host "https://console.aws.amazon.com/lambda/" -ForegroundColor Blue
Write-Host ""
Write-Host "1. Click on your function: meeting-notes-summarizer" -ForegroundColor White
Write-Host "2. Go to Configuration → Environment variables" -ForegroundColor White
Write-Host "3. Click Edit" -ForegroundColor White
Write-Host "4. Add/Update these variables:" -ForegroundColor White
Write-Host "   OUTPUT_BUCKET = $bucketName" -ForegroundColor Green
Write-Host "   STORE_RESULTS = false" -ForegroundColor Green
Write-Host "5. Click Save" -ForegroundColor White
Write-Host ""
$lambdaUpdated = Read-Host "Have you updated Lambda environment variables? (y/n)"

if ($lambdaUpdated -eq "y") {
    Write-Host "✅ Great! Lambda configured." -ForegroundColor Green
} else {
    Write-Host "⚠️  Please update Lambda environment variables." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Step 4: Update IAM Policy" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Go to IAM Console:" -ForegroundColor White
Write-Host "https://console.aws.amazon.com/iam/" -ForegroundColor Blue
Write-Host ""
Write-Host "1. Click Roles → Search for: MeetingSummarizerLambdaRole" -ForegroundColor White
Write-Host "2. Click on the policy attached" -ForegroundColor White
Write-Host "3. Click Edit policy" -ForegroundColor White
Write-Host "4. Find the S3 section and update the Resource line:" -ForegroundColor White
Write-Host "   `"Resource`": `"arn:aws:s3:::$bucketName/*`"" -ForegroundColor Green
Write-Host "5. Click Review policy → Save changes" -ForegroundColor White
Write-Host ""
$iamUpdated = Read-Host "Have you updated IAM policy? (y/n)"

if ($iamUpdated -eq "y") {
    Write-Host "✅ Great! IAM policy configured." -ForegroundColor Green
} else {
    Write-Host "⚠️  Please update IAM policy." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "✅ Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Your S3 configuration:" -ForegroundColor Yellow
Write-Host "Bucket Name: $bucketName" -ForegroundColor White
Write-Host "Region: us-east-1" -ForegroundColor White
Write-Host ""
Write-Host "To test S3 upload:" -ForegroundColor Yellow
Write-Host "1. Open: http://localhost:8503" -ForegroundColor White
Write-Host "2. Check 'Save to S3' in sidebar" -ForegroundColor White
Write-Host "3. Generate a summary" -ForegroundColor White
Write-Host "4. You should see S3 file paths in the success message!" -ForegroundColor White
Write-Host ""
Write-Host "To verify files in S3:" -ForegroundColor Yellow
Write-Host "aws s3 ls s3://$bucketName/ --recursive" -ForegroundColor Green
Write-Host ""
