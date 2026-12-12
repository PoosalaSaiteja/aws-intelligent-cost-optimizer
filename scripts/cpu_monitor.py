import boto3
import csv
import json
import os
from datetime import datetime, timedelta, timezone

REGION = "ap-south-2"
CPU_THRESHOLD = 5.0

def get_running_instances():
    ec2 = boto3.client("ec2", region_name=REGION)

    response = ec2.describe_instances(
        Filters=[
            {"Name": "instance-state-name", "Values": ["running"]}
        ]
    )

    instances = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            instances.append({
                "instance_id": instance["InstanceId"],
                "instance_type": instance["InstanceType"]
            })

    return instances


def get_cpu_average(instance_id):
    cloudwatch = boto3.client("cloudwatch", region_name=REGION)

    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(days=7)

    response = cloudwatch.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[
            {"Name": "InstanceId", "Value": instance_id}
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=3600,
        Statistics=["Average"]
    )

    datapoints = response["Datapoints"]

    if not datapoints:
        return None

    return round(
        sum(point["Average"] for point in datapoints) / len(datapoints),
        2
    )


def main():
    os.makedirs("reports", exist_ok=True)

    instances = get_running_instances()
    results = []

    for instance in instances:
        cpu_average = get_cpu_average(instance["instance_id"])

        if cpu_average is None:
            status = "Insufficient CPU data"
        elif cpu_average < CPU_THRESHOLD:
            status = "Potentially idle"
        else:
            status = "Active"

        results.append({
            "instance_id": instance["instance_id"],
            "instance_type": instance["instance_type"],
            "average_cpu_percent": cpu_average,
            "status": status
        })

    report = {
        "scan_time": datetime.now(timezone.utc).isoformat(),
        "region": REGION,
        "monitoring_period": "7 days",
        "instances_scanned": len(instances),
        "results": results
    }

    with open("reports/cpu_report.json", "w") as file:
        json.dump(report, file, indent=4)

    with open("reports/cpu_report.csv", "w", newline="") as file:
        fieldnames = [
            "instance_id",
            "instance_type",
            "average_cpu_percent",
            "status"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print("CloudWatch CPU Monitoring")
    print("Instances scanned:", len(instances))
    print("CPU report generated successfully.")


if __name__ == "__main__":
    main()
