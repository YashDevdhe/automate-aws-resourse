import boto3

s3 = boto3.client('s3')

def create_bucket(bucket_name):
    try:
        s3.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={
                'LocationConstraint': 'ap-south-1'
            }
        )
        print("✅ S3 Bucket Created:", bucket_name)

    except Exception as e:
        print("❌ S3 Error:", e)


if __name__ == "__main__":
    bucket_name = "automate-bucket123"
    create_bucket(bucket_name)