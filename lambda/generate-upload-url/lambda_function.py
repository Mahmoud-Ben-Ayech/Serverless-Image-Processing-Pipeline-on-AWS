import json
import uuid

def lambda_handler(event, context):

    image_id = str(uuid.uuid4())

    return {
        "statusCode": 200,
        "body": json.dumps({
            "imageId": image_id,
            "uploadUrl": "https://image-upload-source.s3.amazonaws.com/upload",
            "message": "Pre-signed URL generated successfully"
        })
    }