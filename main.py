import pandas as pd
import os
from minio_client import MinioClient

BUCKET_NAME = os.getenv("MINIO_BUCKET_NAME", "test-bucket")
FILE_NAME = "test.csv"
DOWNLOAD_FILE_NAME = "downloaded_test.csv"


def main():
    client = MinioClient()
    df = pd.DataFrame(
        {
            "name": ["Alice", "Bob", "Charlie"],
            "age": [25, 30, 35],
            "city": ["New York", "Los Angeles", "Chicago"],
        }
    )
    df.to_csv("test.csv", index=False)
    client.upload_file(FILE_NAME, BUCKET_NAME, FILE_NAME)
    print("File uploaded successfully")

    client.download_file(BUCKET_NAME, FILE_NAME, DOWNLOAD_FILE_NAME)
    print("File downloaded successfully")
    df = pd.read_csv(DOWNLOAD_FILE_NAME)
    print(df)

    client.list_buckets()
    print("Buckets listed successfully")
    client.list_objects(BUCKET_NAME)
    print("Objects listed successfully")


if __name__ == "__main__":
    main()
