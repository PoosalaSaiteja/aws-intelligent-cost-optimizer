import json
import os
from datetime import datetime, timezone


def load_cost_report():
    path = "reports/cost_analysis.json"

    if not os.path.exists(path):
        raise FileNotFoundError(
            "Cost analysis report not found. Run cost_analyzer.py first."
        )

    with open(path, "r") as file:
        return json.load(file)


def generate_recommendations(summary):
    recommendations = []

    ebs_count = summary.get("unattached_ebs_volumes", 0)
    ec2_count = summary.get("running_ec2_instances", 0)
    idle_count = summary.get("potentially_idle_instances", 0)
    insufficient = summary.get("instances_with_insufficient_data", 0)

    if ebs_count > 0:
        recommendations.append({
            "resource": "EBS",
            "priority": "HIGH",
            "finding": f"{ebs_count} unattached volumes detected.",
            "action": "Review volume ownership and snapshots before deletion."
        })
    else:
        recommendations.append({
            "resource": "EBS",
            "priority": "INFO",
            "finding": "No unattached EBS volumes detected.",
            "action": "No action required based on this scan."
        })

    if ec2_count == 0:
        recommendations.append({
            "resource": "EC2",
            "priority": "INFO",
            "finding": "No running EC2 instances detected.",
            "action": "No running-instance optimization needed in this scan."
        })

    if idle_count > 0:
        recommendations.append({
            "resource": "EC2",
            "priority": "HIGH",
            "finding": f"{idle_count} potentially idle instances detected.",
            "action": "Review CPU history and business requirements before stopping."
        })

    if insufficient > 0:
        recommendations.append({
            "resource": "CloudWatch",
            "priority": "MEDIUM",
            "finding": f"{insufficient} instances lack sufficient CPU data.",
            "action": "Collect more monitoring data before classifying resources."
        })

    return recommendations


def main():
    os.makedirs("reports", exist_ok=True)

    report = load_cost_report()
    summary = report.get("resource_summary", {})

    recommendations = generate_recommendations(summary)

    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "project": "AWS Intelligent Cost Optimizer",
        "region": "ap-south-2",
        "total_recommendations": len(recommendations),
        "recommendations": recommendations,
        "automation_policy": "No resource is stopped or deleted automatically."
    }

    with open("reports/recommendations.json", "w") as file:
        json.dump(output, file, indent=4)

    print("\nINTELLIGENT RECOMMENDATION ENGINE")
    print("---------------------------------")
    print("Recommendations generated:", len(recommendations))

    for item in recommendations:
        print("\nResource:", item["resource"])
        print("Priority:", item["priority"])
        print("Finding:", item["finding"])
        print("Action:", item["action"])

    print("\nReport generated: reports/recommendations.json")


if __name__ == "__main__":
    main()
