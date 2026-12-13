# CloudIntrusion: AWS Attack Path Simulation and Detection

> Exploiting misconfigured AWS environments, mapping how access escalates, and reviewing what the logs reveal.

![AWS](https://img.shields.io/badge/AWS-Cloud%20Security-orange)
![Python](https://img.shields.io/badge/Python-NetworkX-blue)
![Lab](https://img.shields.io/badge/Lab-CloudGoat-red)

## Overview

Cloud breaches often start with small permission mistakes. CloudIntrusion reproduces three of them in a deliberately vulnerable lab, visualises each path as a graph and pairs the attacks with monitoring and defensive controls.

## Scenarios

| Scenario | Weakness | Impact |
|---|---|---|
| `iam_privesc_by_rollback` | User can change a policy's default version | Restores an old admin-level version |
| `lambda_privesc` | Assumable role with `lambda:*` and `iam:PassRole` | Attaches `AdministratorAccess` to the starting user |
| `cloud_breach_s3` | Instance metadata exposes role credentials | Reads data from a private S3 bucket |

## Attack Graphs

**1. IAM policy rollback**

![IAM policy rollback](attack-graphs/iam_privilege_escalation_attack_path.png)

**2. Lambda privilege escalation**

![Lambda privilege escalation](attack-graphs/lambda_attack_path.png)

**3. EC2 to S3 data access**

![EC2 to S3 data access](attack-graphs/ec2_to_s3_data_access_path.png)

## Detection and Defence

- **CloudTrail** records the API activity behind the attacks.
- **AWS Config** tracks resource configuration and checks that CloudTrail is enabled.
- **EventBridge and SNS** send an email alert on `AttachUserPolicy`, validated with a test user.
- **ScoutSuite** assesses the account for misconfigurations.
- **DynamoDB** stores a record of each simulation.
- **Least privilege** is illustrated with a narrowly scoped S3 policy.

## Repository Structure

```text
00-lab-setup/             Scenario setup
01-iam-rollback/          Attack 1 evidence
02-lambda-privesc/        Attack 2 evidence
03-ec2-s3/                Attack 3 evidence
04-detection-monitoring/  CloudTrail, Config, IAM policy
05-validation/            Alerting tests
06-scoutsuite/            Security assessment
07-dynamodb/              Simulation logger
attack-graphs/            Graph scripts and images
```

## Generate the Graphs

```bash
pip install -r requirements.txt
cd attack-graphs
python iam_privilege_escalation_attack_path.py
python lambda_attack_path.py
python ec2_s3_attack_path.py
```

## Future Improvements

- Alert on `SetDefaultPolicyVersion` to catch the rollback attack
- Enforce IMDSv2 on EC2 instances
- Restrict `iam:PassRole` to specific roles
- Enable CloudTrail log file validation

## Disclaimer

This project is for educational purposes only. All testing was done in a lab account using CloudGoat's dummy data. Never test systems without permission.

## Author

**Nida**, final-year student and AWS Certified Cloud Practitioner
