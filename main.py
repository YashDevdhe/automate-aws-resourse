from iam import create_user
from s3 import create_bucket
from ec2 import launch_ec2
import time

def main():
    print("🚀 AWS AUTOMATION STARTED")

    # IAM (unique)
    create_user("auto-user-" + str(int(time.time())))

    # S3 (unique)
    bucket_name = "yash-auto-" + str(int(time.time()))
    create_bucket(bucket_name)

    # EC2
    launch_ec2()

    print("✅ ALL AWS RESOURCES CREATED SUCCESSFULLY")


if __name__ == "__main__":
    main()