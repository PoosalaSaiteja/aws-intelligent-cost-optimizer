AWS Intelligent Cost Optimizer & Infrastructure Health Monitoring Platform

Project Overview

A Python-based AWS DevOps project that identifies potentially wasted cloud resources, monitors infrastructure health, generates cost optimization recommendations, and delivers automated scan results.

The project combines Python, Terraform, AWS Lambda, Amazon EventBridge, and Amazon SNS to demonstrate cloud monitoring, infrastructure automation, and cost optimization.

Business Problem

Unused storage, underutilized compute resources, and poor infrastructure visibility can increase cloud operating costs.

This project helps identify optimization opportunities through automated, read-only resource monitoring and reporting.

Architecture

AWS EC2 and EBS
↓
Python Monitoring Scripts
↓
CloudWatch Metrics and Cost Analysis
↓
Cost Optimization Recommendation Engine
↓
JSON and CSV Reports

Scheduled AWS monitoring:

Amazon EventBridge → AWS Lambda → EC2/EBS Scan → Amazon SNS Email Alerts

Technology Stack

- Amazon Web Services (AWS)
- Amazon EC2
- Amazon EBS
- Amazon CloudWatch
- AWS Cost Explorer
- AWS Lambda
- Amazon EventBridge
- Amazon SNS
- AWS IAM
- Terraform
- Python 3
- AWS CLI
- Git and GitHub

Project Modules

Module| Purpose
ebs_waste_detector.py| Detect unattached EBS volumes
ec2_waste_detector.py| Inventory EC2 resources
cpu_monitor.py| Analyze EC2 CPU utilization
cost_analyzer.py| Consolidate cost and scan results
recommendation_engine.py| Generate optimization recommendations
auto_healing.py| Perform infrastructure health checks

AWS Infrastructure Implementation

- Created IAM execution role with read-only EC2 and CloudWatch permissions.
- Deployed an AWS Lambda function.
- Configured an EventBridge daily schedule.
- Created an SNS topic for email notifications.
- Configured Lambda permissions to publish SNS notifications.
- Configured the SNS topic ARN as a Lambda environment variable.
- Managed AWS infrastructure using Terraform.

Testing Results

Successful Lambda execution:

- Running EC2 instances detected: 0
- Unattached EBS volumes detected: 0
- Lambda execution status: Successful
- EventBridge schedule: Enabled
- SNS email subscription: Confirmed
- SNS test email: Received

These results reflect the AWS environment at the time of testing.

Reports

The Python project generates JSON and CSV reports for infrastructure analysis and optimization recommendations.

Safety and Cost Controls

- Read-only infrastructure scanning.
- No automatic resource deletion.
- No automatic EC2 stop or restart.
- Automatic recovery/remediation is disabled.
- SNS notifications are configured for unattached EBS volume detection.
- No unnecessary EC2 instances are launched for testing.

Future Enhancements

- Approval-based automated remediation.
- Advanced cost anomaly detection.
- More comprehensive monitoring dashboards.
- Additional resource optimization policies.
- Enhanced alert conditions and reporting.

Current Project Status

Python monitoring and reporting modules implemented.

Terraform infrastructure deployed.

AWS Lambda function deployed and tested.

EventBridge daily scheduling configured.

SNS email notification subscription configured and tested.

Author

P. Saiteja

Project: AWS Intelligent Cost Optimizer & Infrastructure Health Monitoring Platform
