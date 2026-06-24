def lambda_handler(event, context):

    file_name = event.get("fileName", "unknown.jpg")

    allowed_extensions = [".jpg", ".jpeg", ".png"]

    is_valid = any(file_name.lower().endswith(ext)
                   for ext in allowed_extensions)

    return {
        "fileName": file_name,
        "status": "VALID" if is_valid else "INVALID"
    }