import boto3

REGION_NAME = "eu-central-1"
BUCKET_NAME = "finder-bucket-test"

s3 = boto3.client(
    "s3",
    aws_access_key_id="your_key",
    aws_secret_access_key="your_secret_key",
    region_name=REGION_NAME,
)


def upload_public_document(doc_path: str, preview_path: str, doc_id: str):
    doc_s3_key = f"public/documents/{doc_id}.pdf"
    preview_s3_key = f"public/previews/{doc_id}.jpg"

    s3.upload_file(doc_path, BUCKET_NAME, doc_s3_key)
    s3.upload_file(preview_path, BUCKET_NAME, preview_s3_key)

    doc_url = f"https://{BUCKET_NAME}.s3.{REGION_NAME}.amazonaws.com/{doc_s3_key}"
    preview_url = (
        f"https://{BUCKET_NAME}.s3.{REGION_NAME}.amazonaws.com/{preview_s3_key}"
    )

    return {"doc_url": doc_url, "preview_url": preview_url}


result = upload_public_document("hep.pdf", "hep.jpg", 1)
print("Документ доступен по ссылке:", result["doc_url"])
print("Превью доступно по ссылке:", result["preview_url"])
