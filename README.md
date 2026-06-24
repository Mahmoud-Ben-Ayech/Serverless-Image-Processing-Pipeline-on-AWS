# Serverless Image Processing Pipeline on AWS

## Project Overview

This project implements a fully serverless image processing pipeline using AWS services.

The solution allows users to upload images to Amazon S3. Uploaded images trigger an event-driven workflow that validates, resizes, watermarks, and stores processed images. Metadata is stored in DynamoDB and notifications are sent through SNS.

Processed images are delivered globally using Amazon CloudFront.

---

## Architecture Diagram

![Architecture](architecture/architecture-diagram.png)

---

## AWS Services Used

- Amazon S3
- Amazon SQS
- AWS Lambda
- AWS Step Functions
- Amazon DynamoDB
- Amazon SNS
- Amazon CloudFront
- Amazon API Gateway
- Amazon CloudWatch
- AWS IAM

---

## Architecture Workflow

1. User requests upload URL.
2. API Gateway invokes Lambda.
3. Lambda generates a pre-signed URL.
4. User uploads image to S3.
5. S3 publishes event to SQS.
6. Lambda polls SQS.
7. Step Functions orchestrates image processing.
8. Image is validated.
9. Image is resized.
10. Watermark is added.
11. Metadata is extracted.
12. Metadata is saved in DynamoDB.
13. Notification is sent through SNS.
14. Processed image is stored in S3.
15. CloudFront serves the image globally.

---

## Benefits

- Fully Serverless
- Highly Available
- Event Driven
- Scalable
- Cost Effective
- Secure

---

## Deployment Steps

Refer to docs/deployment-guide.md

---

## Screenshots

Screenshots are available in the screenshots folder.

---

## Author

Mahmoud Ben Ayech
AWS Graduation Project