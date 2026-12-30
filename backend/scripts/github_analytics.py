import json
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime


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

    total_events = len(events)
    push_events = event_counts.get("PushEvent", 0)
    pull_request_events = event_counts.get("PullRequestEvent", 0)
    issue_events = event_counts.get("IssuesEvent", 0)

    push_ratio = (
        round((push_events / total_events) * 100, 2)
        if total_events > 0 else 0
    )

    most_active_repository = (
        repository_counts.most_common(1)[0][0]
        if repository_counts else None
    )

    productivity_metrics = {
        "push_events": push_events,
        "pull_request_events": pull_request_events,
        "issue_events": issue_events,
        "push_event_ratio": push_ratio,
        "most_active_repository": most_active_repository
    }

    daily_activity = defaultdict(
        lambda: {
            "total_events": 0,
            "push_events": 0,
            "pull_request_events": 0,
            "issue_events": 0
        }
    )

    for event in events:
        timestamp = datetime.fromisoformat(
            event["timestamp"].replace("Z", "+00:00")
        )

        date = timestamp.date().isoformat()
        event_type = event["event_type"]

        daily_activity[date]["total_events"] += 1

        if event_type == "PushEvent":
            daily_activity[date]["push_events"] += 1

        elif event_type == "PullRequestEvent":
            daily_activity[date]["pull_request_events"] += 1

        elif event_type == "IssuesEvent":
            daily_activity[date]["issue_events"] += 1

    daily_activity = dict(sorted(daily_activity.items()))

    most_active_day = (
        max(
            daily_activity,
            key=lambda day: daily_activity[day]["total_events"]
        )
        if daily_activity else None
    )

    summary = {
        "developer": username,
        "total_events": total_events,
        "unique_repositories": len(repository_counts),
        "event_breakdown": dict(event_counts),
        "repository_breakdown": dict(repository_counts),
        "productivity_metrics": productivity_metrics,
        "daily_activity": daily_activity,
        "most_active_day": most_active_day
    }

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("GitHub Activity Analytics")
    print("-------------------------")
    print(f"Developer: {username}")
    print(f"Total Events: {total_events}")
    print(f"Unique Repositories: {len(repository_counts)}")

    print("\nEvent Breakdown:")
    for event_type, count in event_counts.items():
        print(f"{event_type}: {count}")

    print("\nRepository Breakdown:")
    for repository, count in repository_counts.items():
        print(f"{repository}: {count}")

    print("\nProductivity Metrics:")
    print(f"Push Events: {push_events}")
    print(f"Pull Request Events: {pull_request_events}")
    print(f"Issue Events: {issue_events}")
    print(f"Push Event Ratio: {push_ratio}%")
    print(f"Most Active Repository: {most_active_repository}")

    print("\nDaily Activity Analysis:")
    for day, metrics in daily_activity.items():
        print(f"{day}: {metrics['total_events']} events")

    print(f"\nMost Active Day: {most_active_day}")

    print(f"\nSummary saved to: {output_file}")


if __name__ == "__main__":
    username = input("Enter GitHub username: ").strip()
    analyze_github_activity(username)