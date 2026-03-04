import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def compare_dicts(old, new):
    changes = {}

    for key in new:
        if key not in old:
            changes[key] = {
                "change_type": "added",
                "new_value": new[key]
            }
        elif old[key] != new[key]:
            changes[key] = {
                "change_type": "modified",
                "old_value": old[key],
                "new_value": new[key]
            }

    for key in old:
        if key not in new:
            changes[key] = {
                "change_type": "removed",
                "old_value": old[key]
            }

    return changes


if __name__ == "__main__":
    account_id = "ben_electrical"

    v1_path = os.path.join(
        BASE_DIR,
        "outputs",
        "accounts",
        account_id,
        "v1",
        "account_memo.json"
    )

    v2_path = os.path.join(
        BASE_DIR,
        "outputs",
        "accounts",
        account_id,
        "v2",
        "account_memo.json"
    )

    changelog_dir = os.path.join(
        BASE_DIR,
        "changelog",
        account_id
    )

    os.makedirs(changelog_dir, exist_ok=True)

    changelog_path = os.path.join(changelog_dir, "changes.json")

    with open(v1_path, "r", encoding="utf-8") as f:
        v1_data = json.load(f)

    with open(v2_path, "r", encoding="utf-8") as f:
        v2_data = json.load(f)

    differences = compare_dicts(v1_data, v2_data)

    with open(changelog_path, "w", encoding="utf-8") as f:
        json.dump(differences, f, indent=4)

    print("Changelog generated successfully.")