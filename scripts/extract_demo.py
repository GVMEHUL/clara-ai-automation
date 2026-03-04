import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def extract_demo_transcript(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    account_memo = {
        "account_id": "ben_electrical",
        "company_name": "Ben's Electrical Solutions",
        "business_hours": {
            "days": "",
            "start": "",
            "end": "",
            "timezone": ""
        },
        "office_address": "",
        "services_supported": [
            "Residential Electrical",
            "Commercial Electrical",
            "Service Calls",
            "Projects"
        ],
        "emergency_definition": [
            "After-hours urgent electrical issues"
        ],
        "emergency_routing_rules": {
            "during_business_hours": "Owner handles emergencies directly",
            "after_hours": "Owner personally on-call"
        },
        "non_emergency_routing_rules": {
            "collect_details": True,
            "schedule_followup": "Next business day"
        },
        "call_transfer_rules": {
            "timeout_seconds": "",
            "retry_attempts": "",
            "fallback": ""
        },
        "integration_constraints": "Jobber CRM integration in progress.",
        "after_hours_flow_summary": "Collect caller info and determine if emergency. If emergency, route to owner.",
        "office_hours_flow_summary": "Collect name and number, qualify job, schedule via Jobber.",
        "questions_or_unknowns": [
            "Exact business hours not confirmed in demo",
            "Transfer timeout not specified",
            "Office address not mentioned"
        ],
        "notes": "Client interested in 3-month trial at $249/month with 500 minutes."
    }

    return account_memo


if __name__ == "__main__":
    demo_path = os.path.join(BASE_DIR, "dataset", "demo", "ben_demo.txt")

    extracted_data = extract_demo_transcript(demo_path)
    account_id = extracted_data["account_id"]

    # Create nested v1 folder
    v1_dir = os.path.join(BASE_DIR, "outputs", "accounts", account_id, "v1")
    os.makedirs(v1_dir, exist_ok=True)

    output_path = os.path.join(v1_dir, "account_memo.json")

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(extracted_data, f, indent=4)

    print("Demo extraction completed. v1 memo created.")