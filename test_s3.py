from app.aws.s3_client import S3Client

client = S3Client()

video = client.download_video("shraddha.mp4")

print()
print("Downloaded:")
print(video)
