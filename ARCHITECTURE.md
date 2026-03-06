# Architecture Overview

## System Design

This application follows a serverless, event-driven architecture optimized for cost, scalability, and maintainability.

## Architecture Diagram

```
┌─────────────┐
│   Client    │
│ (Web/Mobile)│
└──────┬──────┘
       │ HTTPS POST
       │ /summarize-meeting
       ▼
┌─────────────────────┐
│  Amazon API Gateway │
│   (REST API)        │
└──────┬──────────────┘
       │ Invoke
       ▼
┌─────────────────────┐
│   AWS Lambda        │
│  (Python 3.11)      │
│                     │
│  • Validate input   │
│  • Build prompt     │
│  • Call Bedrock     │
│  • Parse response   │
│  • Store to S3      │
└──┬────────┬─────────┘
   │        │
   │        └─────────────┐
   │                      │
   ▼                      ▼
┌──────────────┐    ┌─────────────┐
│   Amazon     │    │  Amazon S3  │
│   Bedrock    │    │  (Optional) │
│              │    │             │
│ Claude 3     │    │ • Transcripts│
│ Haiku/Sonnet │    │ • Summaries │
└──────────────┘    └─────────────┘
       │
       │ Logs
       ▼
┌──────────────────┐
│ Amazon CloudWatch│
│   (Monitoring)   │
└──────────────────┘
```

## Component Details

### API Gateway
- **Type**: REST API
- **Endpoint**: `/summarize-meeting`
- **Method**: POST
- **Features**: CORS enabled, request validation
- **Integration**: Lambda proxy integration

### Lambda Function
- **Runtime**: Python 3.11
- **Memory**: 512 MB
- **Timeout**: 60 seconds
- **Concurrency**: Default (1000)
- **Handler**: `lambda_function.lambda_handler`

### Bedrock Integration
- **Default Model**: Claude 3 Haiku
- **Alternative**: Claude 3 Sonnet, Titan Text
- **API**: `bedrock-runtime.invoke_model()`
- **Region**: Configurable via environment variable

### S3 Storage (Optional)
- **Structure**:
  - `/transcripts/` - Original meeting text
  - `/summaries/` - Generated JSON summaries
- **Naming**: `{title}_{timestamp}.{ext}`

## Data Flow

1. **Request Reception**
   - Client sends POST request to API Gateway
   - API Gateway validates and forwards to Lambda

2. **Input Processing**
   - Lambda validates request body
   - Extracts transcript text
   - Checks length constraints

3. **Prompt Engineering**
   - Constructs structured prompt
   - Includes instructions and transcript
   - Formats for Claude 3 API

4. **AI Processing**
   - Invokes Bedrock model
   - Receives streaming or complete response
   - Parses JSON from model output

5. **Storage (Optional)**
   - Generates unique filename
   - Stores transcript to S3
   - Stores summary to S3

6. **Response**
   - Formats success response
   - Returns structured JSON
   - Includes S3 keys if stored

## Security Architecture

### Authentication & Authorization
- API Gateway: Can add API keys, IAM auth, or Cognito
- Lambda: Execution role with least-privilege permissions
- Bedrock: IAM-based model access control

### Data Protection
- In-transit: HTTPS/TLS 1.2+
- At-rest: S3 encryption (AES-256)
- Logs: CloudWatch with retention policies

### Network Security
- Lambda: VPC optional (not required for Bedrock)
- API Gateway: Regional endpoint
- S3: Private bucket with IAM access only

## Scalability

### Horizontal Scaling
- Lambda: Auto-scales to 1000 concurrent executions
- API Gateway: Handles 10,000 requests/second
- Bedrock: Managed service, auto-scales

### Performance Optimization
- Lambda memory: 512 MB (balance cost/speed)
- Bedrock model: Haiku for speed, Sonnet for quality
- Response caching: Can add API Gateway caching

## Cost Optimization

### Pay-per-use Model
- No idle costs
- Lambda: Charged per invocation + duration
- Bedrock: Charged per token (input + output)
- S3: Storage + requests

### Cost Controls
- Lambda timeout: Prevents runaway costs
- Input validation: Rejects oversized requests
- Model selection: Haiku cheaper than Sonnet

## Monitoring & Observability

### CloudWatch Metrics
- Lambda invocations, errors, duration
- API Gateway requests, latency, errors
- Custom metrics: Summary quality, token usage

### Logging Strategy
- Lambda: Structured JSON logs
- API Gateway: Access logs
- Bedrock: Request/response logging

### Alerting
- Lambda errors > threshold
- API Gateway 5xx errors
- Bedrock throttling

## Disaster Recovery

### Backup Strategy
- S3: Versioning enabled
- Lambda: Code in version control
- Infrastructure: IaC with CloudFormation/Terraform

### Recovery Procedures
- Lambda: Redeploy from source
- API Gateway: Recreate from configuration
- S3: Restore from versioned objects

## Future Architecture Enhancements

1. **Caching Layer**: Add ElastiCache for repeated requests
2. **Async Processing**: Use SQS for batch processing
3. **Multi-region**: Deploy to multiple regions for HA
4. **CDN**: Add CloudFront for global distribution
5. **Database**: Add DynamoDB for metadata indexing
6. **Streaming**: Implement WebSocket for real-time updates
