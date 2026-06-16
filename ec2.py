import boto3

ec2 = boto3.resource('ec2', region_name='ap-south-1')

def launch_ec2():
    try:
        instances = ec2.create_instances(
            ImageId='ami-0f5ee92e2d63afc18',  # ✅ correct AMI
            MinCount=1,
            MaxCount=1,
            InstanceType='t3.micro'
        )

        instance = instances[0]
        print("⏳ EC2 launching...")

        instance.wait_until_running()
        instance.reload()

        print("✅ EC2 Created:", instance.id)
        print("🌐 Public IP:", instance.public_ip_address)

    except Exception as e:
        print("❌ EC2 Error:", e)


if __name__ == "__main__":
    launch_ec2()