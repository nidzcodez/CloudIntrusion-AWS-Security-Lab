# CloudIntrusion

A hands-on AWS attack and defence lab built on CloudGoat, run in an isolated lab account. It demonstrates three attack paths, maps them as NetworkX graphs and records the supporting evidence.

## Attack paths

| # | Attack | Path | Evidence |
|---|--------|------|----------|
| 1 | IAM policy version rollback | Limited user → `iam:SetDefaultPolicyVersion` → admin policy version | [01-iam-rollback](01-iam-rollback) |
| 2 | Lambda privilege escalation | IAM user → assume role → `iam:PassRole` + Lambda → AdministratorAccess | [02-lambda-privesc](02-lambda-privesc) |
| 3 | EC2 metadata to S3 data access | EC2 → instance metadata → attached role → S3 | [03-ec2-s3](03-ec2-s3) |

### IAM policy version rollback
![IAM attack path](attack-graphs/iam_privilege_escalation_attack_path.png)

### Lambda privilege escalation
![Lambda attack path](attack-graphs/lambda_attack_path.png)

### EC2 to S3
![EC2 to S3 path](attack-graphs/ec2_to_s3_data_access_path.png)

## Detection, defence and assessment
- [CloudTrail, AWS Config and a least-privilege policy](04-detection-monitoring)
- [EventBridge and SNS alerting](05-validation)
- [ScoutSuite assessment](06-scoutsuite)
- [DynamoDB simulation records](07-dynamodb)

## Recommended hardening
- Remove `iam:SetDefaultPolicyVersion` from low-privilege users and delete unused permissive policy versions.
- Restrict `iam:PassRole` to specific role ARNs.
- Require IMDSv2 on EC2 instances.

## Running the graph scripts
```bash
pip install -r requirements.txt
cd attack-graphs
python lambda_attack_path.py
```

## Tools
AWS (IAM, Lambda, EC2, S3, CloudTrail, Config, EventBridge, SNS, DynamoDB), CloudGoat, Pacu, ScoutSuite, Python.

## Disclaimer
For education only. Run these techniques only in accounts you own or are authorised to test.
