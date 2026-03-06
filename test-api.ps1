# PowerShell script to test Meeting Notes Summarizer API
# Replace the URL with your actual API Gateway endpoint

$API_ENDPOINT = "https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting"

Write-Host "=========================================="
Write-Host "Meeting Notes Summarizer - API Tests"
Write-Host "=========================================="

# Test 1: Basic Meeting Summary
Write-Host "`n1. Testing basic meeting summary..."
$body1 = @{
    meeting_title = "Weekly Engineering Sync"
    transcript = "Today we discussed the migration to AWS Bedrock for our AI workloads. The team raised concerns about API Gateway latency issues. Sarah proposed implementing Redis caching to improve performance. We decided to proceed with a Redis proof of concept next sprint. DevOps will configure the test environment. Backend team needs to measure current API Gateway latency under load this week."
} | ConvertTo-Json

try {
    $response1 = Invoke-RestMethod -Uri $API_ENDPOINT -Method Post -Body $body1 -ContentType "application/json"
    Write-Host "Success!" -ForegroundColor Green
    $response1 | ConvertTo-Json -Depth 10
} catch {
    Write-Host "Error: $_" -ForegroundColor Red
}

# Test 2: Product Planning Meeting
Write-Host "`n`n2. Testing product planning meeting..."
$body2 = @{
    meeting_title = "Q2 Product Planning"
    transcript = "The team discussed priorities for Q2. The main focus will be on improving user onboarding experience and reducing churn. Analytics show that 40% of new users don't complete the setup wizard. Decision: Redesign the onboarding flow with a simplified 3-step process instead of the current 7 steps. Design team to create mockups by March 15. Engineering to implement new flow by April 1. Marketing to prepare updated documentation. Risk: Tight timeline may impact quality. We need to ensure adequate testing time."
} | ConvertTo-Json

try {
    $response2 = Invoke-RestMethod -Uri $API_ENDPOINT -Method Post -Body $body2 -ContentType "application/json"
    Write-Host "Success!" -ForegroundColor Green
    $response2 | ConvertTo-Json -Depth 10
} catch {
    Write-Host "Error: $_" -ForegroundColor Red
}

# Test 3: Short Meeting
Write-Host "`n`n3. Testing short meeting..."
$body3 = @{
    transcript = "Quick standup. Everyone is on track. No blockers. Meeting adjourned."
} | ConvertTo-Json

try {
    $response3 = Invoke-RestMethod -Uri $API_ENDPOINT -Method Post -Body $body3 -ContentType "application/json"
    Write-Host "Success!" -ForegroundColor Green
    $response3 | ConvertTo-Json -Depth 10
} catch {
    Write-Host "Error: $_" -ForegroundColor Red
}

# Test 4: Validation Error (empty transcript)
Write-Host "`n`n4. Testing validation error..."
$body4 = @{
    transcript = ""
} | ConvertTo-Json

try {
    $response4 = Invoke-RestMethod -Uri $API_ENDPOINT -Method Post -Body $body4 -ContentType "application/json"
    Write-Host "Success!" -ForegroundColor Green
    $response4 | ConvertTo-Json -Depth 10
} catch {
    Write-Host "Expected error (validation):" -ForegroundColor Yellow
    Write-Host $_.Exception.Message
}

Write-Host "`n`n=========================================="
Write-Host "Tests completed!"
Write-Host "=========================================="
