# Deployment Guide

## Step 1 - Create Source Bucket

Create:

image-upload-source

Enable:

- Versioning
- Server-side Encryption

---

## Step 2 - Create Destination Bucket

Create:

image-processed-output

Enable:

- Versioning
- Encryption

---

## Step 3 - Create SQS Queue

Create:

image-processing-queue

Create DLQ:

image-processing-dlq

---

## Step 4 - Create DynamoDB Table

Table Name:

ImageMetadata

Partition Key:

imageId

---

## Step 5 - Create SNS Topic

Topic:

image-processing-notifications

Subscribe email endpoint.

---

## Step 6 - Deploy Lambda Functions

GenerateUploadURL

Validator

Resize

Watermark

Metadata

---

## Step 7 - Create Step Function

Import workflow.json

---

## Step 8 - Configure S3 Event Notification

S3 → SQS

ObjectCreated

---

## Step 9 - Configure CloudFront

Origin:

image-processed-output bucket

---

## Step 10 - Test

Upload image.

Verify:

- SQS message
- Step Function execution
- DynamoDB record
- SNS notification
- CloudFront image delivery