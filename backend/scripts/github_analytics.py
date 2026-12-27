import json
from pathlib import Path
from collections import Counter


DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def analyze_github_activity(username):
    input_file = DATA_DIR / f"{username}_normalized_events.json"
    output_file = DATA_DIR / f"{username}_activity_summary.json"

    with open(input_file, "r", encoding="utf-8") as file:
        events = json.load(file)

    event_counts = Counter(
        event["event_type"] for event in events
    )

    repository_counts = Counter(
        event["repository"] for event in events
    )

    summary = {
        "developer": username,
        "total_events": len(events),
        "unique_repositories": len(repository_counts),
        "event_breakdown": dict(event_counts),
        "repository_breakdown": dict(repository_counts)
    }

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("GitHub Activity Analytics")
    print("-------------------------")
    print(f"Developer: {username}")
    print(f"Total Events: {len(events)}")
    print(f"Unique Repositories: {len(repository_counts)}")

    print("\nEvent Breakdown:")
    for event_type, count in event_counts.items():
        print(f"{event_type}: {count}")

    print("\nRepository Breakdown:")
    for repository, count in repository_counts.items():
        print(f"{repository}: {count}")

    print(f"\nSummary saved to: {output_file}")


if __name__ == "__main__":
    username = input("Enter GitHub username: ").strip()
    analyze_github_activity(username)