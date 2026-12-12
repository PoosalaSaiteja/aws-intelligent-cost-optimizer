import boto3
import csv
import json
import os
from datetime import datetime, timezone

REGION = "ap-south-2"

def detect_unused_ebs():
    ec2 = boto3.client("ec2", region_name=REGION)

    response = ec2.describe_volumes(
        Filters=[{"Name": "status", "Values": ["available"]}]
    )

    volumes = []

    for volume in response.get("Volumes", []):
        volumes.append({
            "volume_id": volume["VolumeId"],
            "size_gb": volume["Size"],
            "volume_type": volume["VolumeType"],
            "availability_zone": volume["AvailabilityZone"]
        })

    return volumes

def main():
    os.makedirs("reports", exist_ok=True)

    print("AWS Intelligent Cost Optimizer")
    print("Scanning unattached EBS volumes...")

    volumes = detect_unused_ebs()

    report = {
        "scan_time": datetime.now(timezone.utc).isoformat(),
        "region": REGION,
        "total_unused_volumes": len(volumes),
        "volumes": volumes
    }

    with open("reports/ebs_report.json", "w") as f:
        json.dump(report, f, indent=4)

    with open("reports/ebs_report.csv", "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "volume_id", "size_gb",
                "volume_type", "availability_zone"
            ]
        )
        writer.writeheader()
        writer.writerows(volumes)

    print("Unused EBS volumes:", len(volumes))
    print("JSON and CSV reports generated successfully.")

if __name__ == "__main__":
    main()
