from app.aws.s3_client import S3Client

client = S3Client()

latest = client.get_latest_video()

print("Latest Video:")
print(latest)
