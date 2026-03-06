"""
AWS Lambda function for Meeting Notes Summarization using Amazon Bedrock.
This function processes meeting transcripts and generates structured summaries.
"""

import json
import boto3
import os
from datetime import datetime
from typing import Dict, Any

# Initialize AWS clients
bedrock_runtime = boto3.client(
    service_name='bedrock-runtime',
    region_name=os.environ.get('BEDROCK_REGION', 'us-east-1')
)

s3_client = boto3.client('s3')

# Configuration from environment variables
MODEL_ID = os.environ.get('MODEL_ID', 'anthropic.claude-3-haiku-20240307-v1:0')
OUTPUT_BUCKET = os.environ.get('OUTPUT_BUCKET', '')
STORE_RESULTS = os.environ.get('STORE_RESULTS', 'false').lower() == 'true'


def create_bedrock_prompt(transcript: str) -> str:
    """
    Create a structured prompt for the Bedrock model.
    
    Args:
        transcript: Raw meeting transcript text
        
    Returns:
        Formatted prompt string
    """
    prompt = f"""You are an expert meeting assistant with strong analytical skills.

Analyze the following meeting transcript and generate a structured summary.

Return the result as a valid JSON object with these exact fields:
- meeting_title: A concise title for the meeting
- executive_summary: A brief 2-3 sentence overview
- key_discussion_points: Array of main topics discussed
- decisions_made: Array of decisions or conclusions reached
- action_items: Array of objects with "owner", "task", and "deadline" fields
- risks_blockers: Array of identified risks or blockers
- follow_up_topics: Array of items requiring future discussion

Guidelines:
- Keep the output concise, professional, and business-friendly
- If some information is missing, infer carefully only when reasonable
- Do not invent facts that are not supported by the transcript
- Ensure all JSON is properly formatted and valid
- If no action items exist, return an empty array

Meeting Transcript:
{transcript}

Return only the JSON object, no additional text."""
    
    return prompt


def invoke_bedrock_model(prompt: str) -> Dict[str, Any]:
    """
    Invoke AWS Bedrock model with the given prompt.
    
    Args:
        prompt: The formatted prompt to send to Bedrock
        
    Returns:
        Parsed response from the model
        
    Raises:
        Exception: If Bedrock invocation fails
    """
    try:
        # Prepare request body for Claude 3 models
        request_body = {
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 2000,
            "temperature": 0.3,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
        
        # Invoke Bedrock model
        response = bedrock_runtime.invoke_model(
            modelId=MODEL_ID,
            contentType='application/json',
            accept='application/json',
            body=json.dumps(request_body)
        )
        
        # Parse response
        response_body = json.loads(response['body'].read())
        
        # Extract text content from Claude response
        content = response_body.get('content', [])
        if content and len(content) > 0:
            summary_text = content[0].get('text', '')
            
            # Parse JSON from the response
            # Remove markdown code blocks if present
            summary_text = summary_text.strip()
            if summary_text.startswith('```json'):
                summary_text = summary_text[7:]
            if summary_text.startswith('```'):
                summary_text = summary_text[3:]
            if summary_text.endswith('```'):
                summary_text = summary_text[:-3]
            
            summary_json = json.loads(summary_text.strip())
            return summary_json
        else:
            raise Exception("No content in Bedrock response")
            
    except Exception as e:
        print(f"Error invoking Bedrock: {str(e)}")
        raise


def store_to_s3(transcript: str, summary: Dict[str, Any], meeting_title: str) -> Dict[str, str]:
    """
    Store transcript and summary to S3 bucket.
    
    Args:
        transcript: Original meeting transcript
        summary: Generated summary object
        meeting_title: Title of the meeting
        
    Returns:
        Dictionary with S3 object keys
    """
    if not OUTPUT_BUCKET:
        return {}
    
    try:
        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
        safe_title = meeting_title.replace(' ', '_').replace('/', '_')[:50]
        
        # Store transcript
        transcript_key = f"transcripts/{safe_title}_{timestamp}.txt"
        s3_client.put_object(
            Bucket=OUTPUT_BUCKET,
            Key=transcript_key,
            Body=transcript,
            ContentType='text/plain'
        )
        
        # Store summary
        summary_key = f"summaries/{safe_title}_{timestamp}.json"
        s3_client.put_object(
            Bucket=OUTPUT_BUCKET,
            Key=summary_key,
            Body=json.dumps(summary, indent=2),
            ContentType='application/json'
        )
        
        return {
            'transcript_key': transcript_key,
            'summary_key': summary_key
        }
        
    except Exception as e:
        print(f"Error storing to S3: {str(e)}")
        return {}


def validate_request(event: Dict[str, Any]) -> tuple:
    """
    Validate incoming request and extract transcript.
    
    Args:
        event: Lambda event object
        
    Returns:
        Tuple of (is_valid, transcript_or_error_message, request_body)
    """
    try:
        # Parse body if it's a string
        body = event.get('body', {})
        if isinstance(body, str):
            body = json.loads(body)
        
        # Extract transcript
        transcript = body.get('transcript', '').strip()
        
        if not transcript:
            return False, "Missing required field: 'transcript'", None
        
        if len(transcript) < 10:
            return False, "Transcript too short. Please provide meaningful meeting content.", None
        
        if len(transcript) > 100000:
            return False, "Transcript too long. Maximum 100,000 characters.", None
        
        return True, transcript, body
        
    except json.JSONDecodeError:
        return False, "Invalid JSON in request body", None
    except Exception as e:
        return False, f"Request validation error: {str(e)}", None


def lambda_handler(event, context):
    """
    Main Lambda handler function.
    
    Args:
        event: API Gateway event object
        context: Lambda context object
        
    Returns:
        API Gateway response object
    """
    print(f"Received event: {json.dumps(event)}")
    
    try:
        # Validate request
        is_valid, result, request_body = validate_request(event)
        if not is_valid:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    'status': 'error',
                    'message': result
                })
            }
        
        transcript = result
        
        # Check if user wants to save to S3
        save_to_s3_requested = request_body.get('save_to_s3', False) if request_body else False
        
        # Create prompt
        prompt = create_bedrock_prompt(transcript)
        
        # Invoke Bedrock
        print("Invoking Bedrock model...")
        summary = invoke_bedrock_model(prompt)
        
        # Store to S3 if enabled or requested
        s3_keys = {}
        should_store = (STORE_RESULTS and OUTPUT_BUCKET) or (save_to_s3_requested and OUTPUT_BUCKET)
        
        if should_store:
            meeting_title = summary.get('meeting_title', 'meeting')
            s3_keys = store_to_s3(transcript, summary, meeting_title)
            if s3_keys:
                print(f"Stored to S3: {s3_keys}")
        
        # Prepare response
        response_body = {
            'status': 'success',
            'meeting_summary': summary
        }
        
        if s3_keys:
            response_body['storage'] = s3_keys
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps(response_body, indent=2)
        }
        
    except Exception as e:
        print(f"Error processing request: {str(e)}")
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'status': 'error',
                'message': f"Internal server error: {str(e)}"
            })
        }
