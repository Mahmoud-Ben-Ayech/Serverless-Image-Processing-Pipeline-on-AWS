from datetime import datetime

def lambda_handler(event, context):

    metadata = {
        "fileName": "sample-image.jpg",
        "width": 1920,
        "height": 1080,
        "format": "JPEG",
        "processedAt": datetime.utcnow().isoformat()
    }

    return {
        "status": "METADATA_SAVED",
        "metadata": metadata
    }