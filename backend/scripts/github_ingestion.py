
import json
from pathlib import Path

import requests


GITHUB_API_URL = "https://api.github.com"
DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def fetch_github_events(username):
    url = f"{GITHUB_API_URL}/users/{username}/events/public"

    response = requests.get(
        url,
        headers={"Accept": "application/vnd.github+json"},
        timeout=15
    )

    response.raise_for_status()
    return response.json()


def save_events(username, events):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    output_file = DATA_DIR / f"{username}_github_events.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    return output_file


def main():
    username = input("Enter GitHub username: ").strip()

    if not username:
        print("GitHub username cannot be empty.")
        return

    try:
        events = fetch_github_events(username)
        output_file = save_events(username, events)

        print(f"Successfully fetched {len(events)} GitHub events.")
        print(f"Data saved to: {output_file}")

        for event in events[:5]:
            print(
                f"{event['type']} | "
                f"{event['repo']['name']} | "
                f"{event['created_at']}"
            )

    except requests.RequestException as error:
        print(f"Error fetching GitHub events: {error}")


if __name__ == "__main__":
    main()
