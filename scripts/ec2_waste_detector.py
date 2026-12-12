import boto3
import csv
import json
import os
from datetime import datetime, timezone

REGION = "ap-south-2"

def detect_running_instances():
    ec2 = boto3.client("ec2", region_name=REGION)
    response = ec2.describe_instances(
        Filters=[{"Name": "instance-state-name", "Values": ["running"]}]
    )

    instances = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            instances.append({
                "instance_id": instance["InstanceId"],
                "instance_type": instance["InstanceType"],
                "launch_time": str(instance["LaunchTime"]),
                "state": instance["State"]["Name"]
            })

    return instances

def main():
    os.makedirs("reports", exist_ok=True)

    instances = detect_running_instances()

    report = {
        "scan_time": datetime.now(timezone.utc).isoformat(),
        "region": REGION,
        "running_instances": len(instances),
        "instances": instances,
        "note": "Running instances require utilization analysis before classifying them as waste."
    }

    with open("reports/ec2_report.json", "w") as file:
        json.dump(report, file, indent=4)

    with open("reports/ec2_report.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["instance_id", "instance_type", "launch_time", "state"]
        )
        writer.writeheader()
        writer.writerows(instances)

    print("AWS EC2 Resource Scanner")
    print("Running instances detected:", len(instances))
    print("JSON and CSV reports generated.")

if __name__ == "__main__":
    main()
