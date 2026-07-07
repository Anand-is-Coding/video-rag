import os
from pathlib import Path

import boto3
from dotenv import load_dotenv

load_dotenv()


class S3Client:

    def __init__(self):

        self.bucket = os.getenv("S3_BUCKET_NAME")

        self.s3 = boto3.client(
            "s3",
            aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
            aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
            region_name=os.getenv("AWS_REGION"),
        )

    def download_video(self, object_key):

        download_dir = Path("downloads")
        download_dir.mkdir(exist_ok=True)

        local_file = download_dir / Path(object_key).name

        self.s3.download_file(
            self.bucket,
            object_key,
            str(local_file)
        )

        return local_file

    def get_latest_video(self):

        response = self.s3.list_objects_v2(
            Bucket=self.bucket
        )

        if "Contents" not in response:
            raise Exception("Bucket is empty.")

        videos = []

        for obj in response["Contents"]:

            key = obj["Key"].lower()

            if key.endswith((".mp4", ".mov", ".avi", ".mkv")):
                videos.append(obj)

        if not videos:
            raise Exception("No video files found in bucket.")

        latest = max(
            videos,
            key=lambda x: x["LastModified"]
        )

        return latest["Key"]
