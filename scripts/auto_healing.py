import json
import os
from datetime import datetime, timezone


def load_report(filename):
    path = os.path.join("reports", filename)

    if not os.path.exists(path):
        return None

    with open(path, "r") as file:
        return json.load(file)


def run_health_checks():
    events = []

    ec2 = load_report("ec2_report.json")
    cpu = load_report("cpu_report.json")

    if ec2 is None:
        events.append({
            "component": "EC2",
            "status": "UNKNOWN",
            "issue": "EC2 report is missing.",
            "recommended_action": "Run the EC2 resource scanner."
        })

    if cpu is None:
        events.append({
            "component": "CloudWatch",
            "status": "UNKNOWN",
            "issue": "CPU monitoring report is missing.",
            "recommended_action": "Run the CPU monitoring module."
        })

    if ec2 is not None and cpu is not None:
        instances = ec2.get("instances", [])
        cpu_results = cpu.get("results", [])

        if not instances:
            events.append({
                "component": "EC2",
                "status": "HEALTHY",
                "issue": "No running instances found in the scan.",
                "recommended_action": "No recovery action required."
            })

        for instance in instances:
            instance_id = instance["instance_id"]

            matching = [
                item for item in cpu_results
                if item.get("instance_id") == instance_id
            ]

            if not matching:
                events.append({
                    "component": instance_id,
                    "status": "WARNING",
                    "issue": "CPU monitoring result is missing.",
                    "recommended_action": "Check CloudWatch monitoring data."
                })

        for item in cpu_results:
            if item.get("status") == "Insufficient CPU data":
                events.append({
                    "component": item["instance_id"],
                    "status": "WARNING",
                    "issue": "Insufficient CPU monitoring data.",
                    "recommended_action": "Investigate metric availability."
                })

    return events


def main():
    os.makedirs("reports", exist_ok=True)

    events = run_health_checks()

    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": "AWS Intelligent Cost Optimizer",
        "region": "ap-south-2",
        "health_checks": len(events),
        "events": events,
        "automation_mode": "Detection and recommendation only",
        "automatic_recovery": False
    }

    with open("reports/auto_healing_report.json", "w") as file:
        json.dump(report, file, indent=4)

    print("\nINFRASTRUCTURE HEALTH MONITOR")
    print("--------------------------------")

    for event in events:
        print("Component:", event["component"])
        print("Status:", event["status"])
        print("Issue:", event["issue"])
        print("Action:", event["recommended_action"])
        print()

    print("Health checks completed:", len(events))
    print("Report: reports/auto_healing_report.json")
    print("Automatic recovery: DISABLED")


if __name__ == "__main__":
    main()
