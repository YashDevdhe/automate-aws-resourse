import boto3

iam = boto3.client('iam')

def create_user(username):
    try:
        response = iam.create_user(UserName=username)
        print("✅ IAM User Created:", response['User']['UserName'])
    except Exception as e:
        print("❌ IAM Error:", e)


if __name__ == "__main__":
    create_user("auto-user-1")