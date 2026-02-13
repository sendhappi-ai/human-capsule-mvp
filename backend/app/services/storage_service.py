from uuid import uuid4


def build_mock_upload_url(filename: str) -> str:
    safe_name = filename.replace(" ", "_")
    return f"https://mock-s3.local/{uuid4()}-{safe_name}"
