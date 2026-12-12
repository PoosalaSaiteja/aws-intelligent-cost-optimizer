import json
import os
from datetime import datetime, timezone


def load_report(filename):
    path = os.path.join("reports", filename)

    if not os.path.exists(path):
        print("Report missing:", filename)
        return {}

    with open(path, "r") as file:
        return json.load(file)


def main():
    os.makedirs("reports", exist_ok=True)

    ebs = load_report("ebs_report.json")
    ec2 = load_report("ec2_report.json")
    cpu = load_report("cpu_report.json")

    ebs_volumes = ebs.get("volumes", [])
    running_instances = ec2.get("instances", [])
    cpu_results = cpu.get("results", [])

    potentially_idle = [
        item for item in cpu_results
        if item.get("status") == "Potentially idle"
    ]

    insufficient_data = [
        item for item in cpu_results
        if item.get("status") == "Insufficient CPU data"
    ]

    analysis = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": "AWS Intelligent Cost Optimizer",
        "region": "ap-south-2",
        "resource_summary": {
            "unattached_ebs_volumes": len(ebs_volumes),
            "running_ec2_instances": len(running_instances),
            "instances_with_cpu_data": len(cpu_results),
            "potentially_idle_instances": len(potentially_idle),
            "instances_with_insufficient_data": len(insufficient_data)
        },
        "recommendations": [],
        "cost_estimation": {
            "status": "Not calculated",
            "reason": "Actual resource pricing and usage data are required."
        }
    }

    if not ebs_volumes:
        analysis["recommendations"].append(
            "No unattached EBS volumes detected in the scan."
        )
    else:
        analysis["recommendations"].append(
            "Review unattached EBS volumes before considering deletion."
        )

    if not running_instances:
        analysis["recommendations"].append(

            "No running EC2 instances detected."
        )

    if potentially_idle:
        analysis["recommendations"].append(
            "Review potentially idle EC2 instances before taking action."
        )

    if insufficient_data:
        analysis["recommendations"].append(
            "Collect sufficient CPU metrics before classifying instances."
        )

    if not analysis["recommendations"]:
        analysis["recommendations"].append(
            "Review resource reports for optimization opportunities."
        )

    with open("reports/cost_analysis.json", "w") as file:
        json.dump(analysis, file, indent=4)

    print("\nAWS COST OPTIMIZATION ANALYSIS")
    print("--------------------------------")
    print("Unattached EBS volumes:", len(ebs_volumes))
    print("Running EC2 instances:", len(running_instances))
    print("Potentially idle instances:", len(potentially_idle))
    print("Cost analysis report generated successfully.")
    print("Report: reports/cost_analysis.json")


if __name__ == "__main__":
    main()
