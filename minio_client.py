import boto3
import os
from dotenv import load_dotenv

load_dotenv()


class MinioClient:
    _s3_client: boto3.client = None

    def __init__(self):
        self._s3_client = boto3.client(
            "s3",
            endpoint_url=os.getenv("MINIO_ENDPOINT"),
            aws_access_key_id=os.getenv("MINIO_ROOT_USER"),
            aws_secret_access_key=os.getenv("MINIO_ROOT_PASSWORD"),
            region_name=os.getenv("MINIO_REGION"),
            verify=False,
        )

    def upload_file(self, file_name: str, bucket: str, object_name: str = None):
        if object_name is None:
            object_name = os.path.basename(file_name)
        self._s3_client.upload_file(file_name, bucket, object_name)

    def download_file(self, bucket: str, object_name: str, file_name: str):
        self._s3_client.download_file(bucket, object_name, file_name)

    def list_buckets(self):
        return self._s3_client.list_buckets()

    def list_objects(self, bucket: str):
        return self._s3_client.list_objects(Bucket=bucket)
