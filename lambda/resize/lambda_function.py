def lambda_handler(event, context):

    return {
        "status": "RESIZED",
        "generatedSizes": [
            "thumbnail-150x150",
            "medium-800x600",
            "large-1920x1080"
        ]
    }