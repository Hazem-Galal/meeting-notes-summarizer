#!/bin/bash

# Meeting Notes Summarizer - API Test Examples
# Replace YOUR-API-ID with your actual API Gateway ID

API_ENDPOINT="https://YOUR-API-ID.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting"

echo "=========================================="
echo "Meeting Notes Summarizer - API Tests"
echo "=========================================="

# Test 1: Basic Meeting Summary
echo -e "\n1. Testing basic meeting summary..."
curl -X POST $API_ENDPOINT \
  -H "Content-Type: application/json" \
  -d '{
    "meeting_title": "Weekly Engineering Sync",
    "transcript": "Today we discussed the migration to AWS Bedrock for our AI workloads. The team raised concerns about API Gateway latency issues. Sarah proposed implementing Redis caching to improve performance. We decided to proceed with a Redis proof of concept next sprint. DevOps will configure the test environment. Backend team needs to measure current API Gateway latency under load this week."
  }'

# Test 2: Product Planning Meeting
echo -e "\n\n2. Testing product planning meeting..."
curl -X POST $API_ENDPOINT \
  -H "Content-Type: application/json" \
  -d '{
    "meeting_title": "Q2 Product Planning",
    "transcript": "The team discussed priorities for Q2. The main focus will be on improving user onboarding experience and reducing churn. Analytics show that 40% of new users dont complete the setup wizard. Decision: Redesign the onboarding flow with a simplified 3-step process instead of the current 7 steps. Design team to create mockups by March 15. Engineering to implement new flow by April 1. Marketing to prepare updated documentation. Risk: Tight timeline may impact quality. We need to ensure adequate testing time."
  }'

# Test 3: Short Meeting
echo -e "\n\n3. Testing short meeting..."
curl -X POST $API_ENDPOINT \
  -H "Content-Type: application/json" \
  -d '{
    "transcript": "Quick standup. Everyone is on track. No blockers. Meeting adjourned."
  }'

# Test 4: Validation Error (empty transcript)
echo -e "\n\n4. Testing validation error..."
curl -X POST $API_ENDPOINT \
  -H "Content-Type: application/json" \
  -d '{
    "transcript": ""
  }'

# Test 5: Complex Meeting with Multiple Action Items
echo -e "\n\n5. Testing complex meeting..."
curl -X POST $API_ENDPOINT \
  -H "Content-Type: application/json" \
  -d '{
    "meeting_title": "Security Review",
    "transcript": "Security team reviewed the latest penetration test results. Three critical vulnerabilities were identified in the authentication system. Decision: Implement multi-factor authentication by end of month. John will lead the MFA implementation. Sarah will conduct code review of authentication module by Friday. Mike will update security documentation. Risk: Current system is vulnerable to brute force attacks. We need to implement rate limiting immediately. Follow-up meeting scheduled for next week to review MFA implementation progress. Additional concern: Third-party API keys are stored in plain text and need to be moved to AWS Secrets Manager."
  }'

echo -e "\n\n=========================================="
echo "Tests completed!"
echo "=========================================="
