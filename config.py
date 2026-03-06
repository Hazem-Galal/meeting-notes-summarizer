"""
Configuration management for Meeting Notes Summarizer
Loads settings from environment variables and .env file
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# AWS Configuration
AWS_REGION = os.getenv('AWS_REGION', 'us-east-1')
AWS_ACCESS_KEY_ID = os.getenv('AWS_ACCESS_KEY_ID', '')
AWS_SECRET_ACCESS_KEY = os.getenv('AWS_SECRET_ACCESS_KEY', '')

# Bedrock Configuration
BEDROCK_REGION = os.getenv('BEDROCK_REGION', 'us-east-1')
MODEL_ID = os.getenv('MODEL_ID', 'anthropic.claude-3-haiku-20240307-v1:0')

# API Configuration
API_ENDPOINT = os.getenv('API_ENDPOINT', 'https://ruxhswo1xi.execute-api.us-east-1.amazonaws.com/prod/summarize-meeting')

# S3 Configuration
OUTPUT_BUCKET = os.getenv('OUTPUT_BUCKET', '')
STORE_RESULTS = os.getenv('STORE_RESULTS', 'false').lower() == 'true'

# App Configuration
APP_NAME = os.getenv('APP_NAME', 'Meeting Notes Summarizer')
APP_VERSION = os.getenv('APP_VERSION', '1.0.0')
DEBUG = os.getenv('DEBUG', 'false').lower() == 'true'

# Validation
def validate_config():
    """Validate required configuration"""
    errors = []
    
    if not API_ENDPOINT:
        errors.append("API_ENDPOINT is required")
    
    if STORE_RESULTS and not OUTPUT_BUCKET:
        errors.append("OUTPUT_BUCKET is required when STORE_RESULTS is true")
    
    if errors:
        raise ValueError(f"Configuration errors: {', '.join(errors)}")
    
    return True

# Print configuration (for debugging)
def print_config():
    """Print current configuration (without sensitive data)"""
    print(f"App Name: {APP_NAME}")
    print(f"Version: {APP_VERSION}")
    print(f"AWS Region: {AWS_REGION}")
    print(f"Bedrock Region: {BEDROCK_REGION}")
    print(f"Model ID: {MODEL_ID}")
    print(f"API Endpoint: {API_ENDPOINT}")
    print(f"Store Results: {STORE_RESULTS}")
    if OUTPUT_BUCKET:
        print(f"Output Bucket: {OUTPUT_BUCKET}")
    print(f"Debug Mode: {DEBUG}")

if __name__ == "__main__":
    print_config()
    validate_config()
    print("\n✅ Configuration is valid!")
