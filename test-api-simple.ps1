# Simple PowerShell test for Meeting Notes Summarizer
# Quick one-shot test

$API_ENDPOINT = "https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting"

Write-Host "Testing Meeting Notes Summarizer API..." -ForegroundColor Cyan

$requestBody = @{
    transcript = "Today we discussed API performance. Sarah will implement caching by Friday. Mike raised concerns about database latency. We decided to proceed with Redis implementation."
} | ConvertTo-Json

Write-Host "`nSending request..." -ForegroundColor Yellow

try {
    $response = Invoke-RestMethod -Uri $API_ENDPOINT -Method Post -Body $requestBody -ContentType "application/json"
    
    Write-Host "`nSuccess! Here's your summary:" -ForegroundColor Green
    Write-Host "================================" -ForegroundColor Green
    
    $summary = $response.meeting_summary
    
    Write-Host "`nMeeting Title: $($summary.meeting_title)" -ForegroundColor Cyan
    Write-Host "`nExecutive Summary:" -ForegroundColor Cyan
    Write-Host $summary.executive_summary
    
    Write-Host "`nKey Discussion Points:" -ForegroundColor Cyan
    $summary.key_discussion_points | ForEach-Object { Write-Host "  - $_" }
    
    Write-Host "`nDecisions Made:" -ForegroundColor Cyan
    $summary.decisions_made | ForEach-Object { Write-Host "  - $_" }
    
    Write-Host "`nAction Items:" -ForegroundColor Cyan
    $summary.action_items | ForEach-Object { 
        Write-Host "  - $($_.owner): $($_.task) (Due: $($_.deadline))"
    }
    
    if ($summary.risks_blockers.Count -gt 0) {
        Write-Host "`nRisks/Blockers:" -ForegroundColor Cyan
        $summary.risks_blockers | ForEach-Object { Write-Host "  - $_" }
    }
    
    if ($summary.follow_up_topics.Count -gt 0) {
        Write-Host "`nFollow-up Topics:" -ForegroundColor Cyan
        $summary.follow_up_topics | ForEach-Object { Write-Host "  - $_" }
    }
    
    Write-Host "`n================================" -ForegroundColor Green
    Write-Host "Full JSON Response:" -ForegroundColor Yellow
    $response | ConvertTo-Json -Depth 10
    
} catch {
    Write-Host "`nError occurred:" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    
    if ($_.ErrorDetails.Message) {
        Write-Host "`nError Details:" -ForegroundColor Red
        $_.ErrorDetails.Message
    }
}
