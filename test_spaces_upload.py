import os
import boto3

print("=== 环境变量检查 ===")
print("AWS_ACCESS_KEY_ID:", os.environ.get("AWS_ACCESS_KEY_ID"))
print("AWS_SECRET_ACCESS_KEY 长度:", len(os.environ.get("AWS_SECRET_ACCESS_KEY", "")))
print("MLFLOW_S3_ENDPOINT_URL:", os.environ.get("MLFLOW_S3_ENDPOINT_URL"))

endpoint = os.environ.get("MLFLOW_S3_ENDPOINT_URL")
access_key = os.environ.get("AWS_ACCESS_KEY_ID")
secret_key = os.environ.get("AWS_SECRET_ACCESS_KEY")

print("Endpoint:", endpoint)
print("Access key (first 4 chars):", access_key[:4] if access_key else None)

s3 = boto3.client(
    "s3",
    endpoint_url=endpoint,
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
)

BUCKET = "mlflow-bucket-jiayu"

print("尝试往 Spaces 里写入 test-upload-from-boto3.txt ...")

s3.put_object(
    Bucket=BUCKET,
    Key="test-upload-from-boto3.txt",
    Body=b"hello from boto3",
)

print("✅ 上传成功！")

