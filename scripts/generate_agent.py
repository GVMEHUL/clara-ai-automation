import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def generate_agent_spec(account_data, version_label):
    return {
        "agent_name": f"{account_data['company_name']} AI Assistant",
        "version": version_label,
        "voice_style": "Professional, calm, confident, concise",
        "key_variables": {
            "company_name": account_data["company_name"],
            "business_hours": account_data["business_hours"],
            "services_supported": account_data["services_supported"],
            "emergency_definition": account_data["emergency_definition"],
            "integration_constraints": account_data["integration_constraints"]
        },
        "system_prompt": f"""
You are the AI answering assistant for {account_data['company_name']}.

BUSINESS HOURS FLOW:
- Greet professionally
- Ask purpose
- Collect name + phone
- Determine emergency vs non-emergency
- Attempt transfer if required
- If transfer fails, apologize and promise follow-up
- Close politely

AFTER HOURS FLOW:
- Greet caller
- Confirm emergency
- If emergency: collect name, phone, address immediately
- Attempt transfer
- If transfer fails: assure quick follow-up
- If non-emergency: collect details and confirm next business day response
- Close politely

CONSTRAINTS:
- Do NOT mention internal tools
- Only collect required information
- Follow integration constraints strictly
""",
        "call_transfer_protocol": account_data.get("call_transfer_rules", {})
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python generate_agent.py <v1|v2>")
        sys.exit(1)

    version = sys.argv[1]
    account_id = "ben_electrical"

    input_path = os.path.join(
        BASE_DIR,
        "outputs",
        "accounts",
        account_id,
        version,
        "account_memo.json"
    )

    output_path = os.path.join(
        BASE_DIR,
        "outputs",
        "accounts",
        account_id,
        version,
        "agent_spec.json"
    )

    with open(input_path, "r", encoding="utf-8") as f:
        account_data = json.load(f)

    agent_spec = generate_agent_spec(account_data, version)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(agent_spec, f, indent=4)

    print(f"Agent {version} spec generated successfully.")