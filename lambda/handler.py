import boto3
import json

def lambda_handler(event, context):
    ec2 = boto3.client("ec2")

    instances = ec2.describe_instances()
    volumes = ec2.describe_volumes()

    running = 0
    for reservation in instances["Reservations"]:
        for instance in reservation["Instances"]:
            if instance["State"]["Name"] == "running":
                running += 1

    unattached = sum(
        1 for volume in volumes["Volumes"]
        if volume["State"] == "available"
    )

    result = {
        "running_ec2_instances": running,
        "unattached_ebs_volumes": unattached,
        "message": "Read-only infrastructure scan completed"
    }

    print(json.dumps(result))
    return result
