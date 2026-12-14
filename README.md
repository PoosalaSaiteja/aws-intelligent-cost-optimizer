# AWS Intelligent Cost Optimizer & Auto-Healing Platform

## Project Overview
A Python-based AWS cloud cost optimization and infrastructure health monitoring project.

It identifies potentially wasted AWS resources, analyzes infrastructure utilization, generates cost optimization recommendations, and produces JSON and CSV reports.

## Business Problem
Unused storage, underutilized compute resources, and poor infrastructure visibility can increase cloud operating costs.

This project provides automated, read-only analysis to help identify optimization opportunities.

## Architecture

AWS EC2 and EBS
       |
       v
Python Monitoring Scripts
       |
       v
CloudWatch CPU Metrics
       |
       v
Cost Analysis Engine
       |
       v
Recommendation Engine
       |
       v
JSON and CSV Reports

## Technology Stack
- Amazon Web Services (AWS)
- Amazon EC2
- Amazon EBS
- Amazon CloudWatch
- AWS Cost Explorer (limited cost lookup)
- Python 3
- AWS CLI
- Git and GitHub

## Project Modules

| Module | Purpose |
|---|---|
| ebs_waste_detector.py | Detect unattached EBS volumes |
| ec2_waste_detector.py | Inventory EC2 resources |
| cpu_monitor.py | Analyze EC2 CPU utilization |
| cost_analyzer.py | Combine scan results |
| recommendation_engine.py | Generate optimization recommendations |
| auto_healing.py | Infrastructure health checks |

## Reports
The project generates JSON and CSV reports for analysis and documentation.

## Safety
- Read-only resource scanning.
- No automatic resource deletion.
- No automatic EC2 stop or restart.
- Automatic recovery remains disabled.

## Current Status
Python-based monitoring, analysis, recommendation generation, and reporting modules implemented and tested.

Terraform infrastructure, Lambda deployment, scheduled monitoring, and alert integration are planned enhancements.

## Future Enhancements
- Terraform infrastructure as code.
- AWS Lambda integration.
- EventBridge scheduled execution.
- SNS notifications.
- Approval-based remediation.

## Author
P. Saiteja
