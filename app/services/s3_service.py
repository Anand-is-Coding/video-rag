import os
from pathlib import Path

import boto3

from dotenv import load_dotenv

load_dotenv()


class S3Service:

    def __init__(self):

        self.bucket_name = os.getenv("S3_BUCKET_NAME")

        self.s3_client = boto3.client(

            "s3",

            aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),

            aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),

            region_name=os.getenv("AWS_REGION")

        )

    def test_connection(self):

        print("=" * 60)
        print("CONNECTING TO AWS S3")
        print("=" * 60)

        response = self.s3_client.list_objects_v2(
            Bucket=self.bucket_name
        )

        print(f"\nBucket : {self.bucket_name}")

        print("\nFiles:\n")

        if "Contents" not in response:
            print("Bucket is empty.")
            return

        for file in response["Contents"]:
            print(file["Key"])

    def download_video(self, file_name, download_folder="uploads"):

        download_folder = Path(download_folder)

        download_folder.mkdir(parents=True, exist_ok=True)

        local_file = download_folder / file_name

        print("\nDownloading video...\n")

        self.s3_client.download_file(

            self.bucket_name,

            file_name,

            str(local_file)

        )

        print(f"Download completed : {local_file}")

        return local_file

    def get_latest_video(self):

        response = self.s3_client.list_objects_v2(
            Bucket=self.bucket_name
        )

        for obj in response.get("Contents", []):
            print(obj["Key"], obj["LastModified"], flush=True)

        if "Contents" not in response:
            raise Exception("No videos found in S3 bucket.")

        video_files = [
            f for f in response["Contents"]
            if f["Key"].lower().endswith((".mp4", ".mov", ".avi", ".mkv")) and not f["Key"].startswith("outputs/")
        ]

        if not video_files:
            raise Exception("No video files (.mp4, .mov, etc.) found in S3 bucket.")

        latest_file = max(
            video_files,
            key=lambda file: file["LastModified"]
        )

        print("\nLatest Uploaded Video:")
        print(latest_file["Key"])

        return latest_file["Key"]

    def upload_script(

        self,

        local_script,

        s3_folder="outputs"

    ):

        object_name = (

            f"{s3_folder}/"

            f"{Path(local_script).name}"

        )

        self.s3_client.upload_file(

            str(local_script),

            self.bucket_name,

            object_name

        )

        return object_name
