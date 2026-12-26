import json
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def normalize_github_events(username):
    input_file = DATA_DIR / f"{username}_github_events.json"
    output_file = DATA_DIR / f"{username}_normalized_events.json"

    with open(input_file, "r", encoding="utf-8") as file:
        events = json.load(file)

    normalized_events = []

    for event in events:
        normalized_event = {
            "event_id": event.get("id"),
            "developer": event.get("actor", {}).get("login"),
            "event_type": event.get("type"),
            "repository": event.get("repo", {}).get("name"),
            "timestamp": event.get("created_at")
        }

        normalized_events.append(normalized_event)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(normalized_events, file, indent=4)

    print(f"Total normalized events: {len(normalized_events)}")
    print(f"Normalized data saved to: {output_file}")

    if normalized_events:
        print("\nSample normalized event:")
        print(json.dumps(normalized_events[0], indent=4))


if __name__ == "__main__":
    username = input("Enter GitHub username: ").strip()
    normalize_github_events(username)