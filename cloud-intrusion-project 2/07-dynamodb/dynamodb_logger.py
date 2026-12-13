import boto3
from datetime import datetime, timezone

TABLE_NAME = "CloudIntrusion-Simulation-Results"
REGION = "us-east-1"
PROFILE = "default"

session = boto3.Session(profile_name=PROFILE)

dynamodb = session.resource(
    "dynamodb",
    region_name=REGION
)

table = dynamodb.Table(TABLE_NAME)


def log_simulation(
    attack_id,
    attack_name,
    service,
    attack_status,
    defense_control,
    detection_status,
    evidence
):
    item = {
        "attack_id": attack_id,
        "attack_name": attack_name,
        "service": service,
        "attack_status": attack_status,
        "defense_control": defense_control,
        "detection_status": detection_status,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "evidence": evidence
    }

    table.put_item(Item=item)

    print(f"{attack_id} logged successfully.")


log_simulation(
    "ATTACK-001",
    "IAM Privilege Escalation",
    "IAM",
    "Completed",
    "IAM Least Privilege",
    "CloudTrail Logged",
    "IAM attack graph and CloudTrail evidence"
)

log_simulation(
    "ATTACK-002",
    "Lambda Privilege Escalation",
    "Lambda",
    "Completed",
    "CloudTrail + EventBridge + SNS",
    "Detected",
    "Lambda attack graph and CloudTrail evidence"
)

log_simulation(
    "ATTACK-003",
    "EC2/IMDS to S3 Data Access",
    "EC2 + S3",
    "Completed",
    "IAM Least Privilege + CloudTrail",
    "CloudTrail Logged",
    "EC2/IMDS evidence, S3 evidence, and EC2 to S3 attack graph"
)
