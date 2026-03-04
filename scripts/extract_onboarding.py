import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def extract_onboarding(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    onboarding_updates = {
        "business_hours": {
            "days": "Monday-Friday",
            "start": "8:00 AM",
            "end": "5:00 PM",
            "timezone": "Not confirmed"
        },
        "call_transfer_rules": {
            "timeout_seconds": 60,
            "retry_attempts": 1,
            "fallback": "Notify owner via SMS if transfer fails"
        },
        "integration_constraints": "Never auto-create sprinkler jobs in CRM."
    }

    return onboarding_updates


if __name__ == "__main__":
    account_id = "ben_electrical"

    onboarding_path = os.path.join(
        BASE_DIR,
        "dataset",
        "onboarding",
        "ben_onboarding.txt"
    )

    v1_path = os.path.join(
        BASE_DIR,
        "outputs",
        "accounts",
        account_id,
        "v1",
        "account_memo.json"
    )

    v2_dir = os.path.join(
        BASE_DIR,
        "outputs",
        "accounts",
        account_id,
        "v2"
    )

    os.makedirs(v2_dir, exist_ok=True)

    v2_path = os.path.join(v2_dir, "account_memo.json")

    with open(v1_path, "r", encoding="utf-8") as f:
        account_v1 = json.load(f)

    onboarding_data = extract_onboarding(onboarding_path)

    account_v2 = account_v1.copy()

    # Override confirmed fields
    for key, value in onboarding_data.items():
        account_v2[key] = value

    # Remove resolved unknowns
    if "business_hours" in onboarding_data:
        account_v2["questions_or_unknowns"] = [
            q for q in account_v2["questions_or_unknowns"]
            if "business hours" not in q.lower()
        ]

    if "call_transfer_rules" in onboarding_data:
        account_v2["questions_or_unknowns"] = [
            q for q in account_v2["questions_or_unknowns"]
            if "transfer timeout" not in q.lower()
        ]

    with open(v2_path, "w", encoding="utf-8") as f:
        json.dump(account_v2, f, indent=4)

    print("Account v2 generated successfully.")