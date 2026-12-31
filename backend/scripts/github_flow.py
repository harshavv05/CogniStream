
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


SESSION_GAP_MINUTES = 30


def parse_timestamp(timestamp):
    return datetime.fromisoformat(
        timestamp.replace("Z", "+00:00")
    ).astimezone(timezone.utc)


def analyze_sessions(events, gap_minutes=SESSION_GAP_MINUTES):
    if gap_minutes <= 0:
        raise ValueError("Session gap must be greater than zero")

    if not events:
        return []

    sorted_events = sorted(
        events,
        key=lambda event: parse_timestamp(event["timestamp"])
    )

    sessions = []
    current_session = [sorted_events[0]]

    for event in sorted_events[1:]:
        previous_time = parse_timestamp(
            current_session[-1]["timestamp"]
        )
        current_time = parse_timestamp(event["timestamp"])

        gap = (current_time - previous_time).total_seconds() / 60

        if gap > gap_minutes:
            sessions.append(current_session)
            current_session = [event]
        else:
            current_session.append(event)

    sessions.append(current_session)
    return sessions


def generate_session_summary(events):
    sessions = analyze_sessions(events)

    session_details = []
    durations = []
    single_event_sessions = 0

    for index, session in enumerate(sessions, start=1):
        start_time = parse_timestamp(session[0]["timestamp"])
        end_time = parse_timestamp(session[-1]["timestamp"])

        if len(session) > 1:
            duration = round(
                (end_time - start_time).total_seconds() / 60, 2
            )
            durations.append(duration)
        else:
            duration = None
            single_event_sessions += 1

        session_details.append({
            "session_id": index,
            "start_time": start_time.isoformat(),
            "end_time": end_time.isoformat(),
            "duration_minutes": duration,
            "total_events": len(session),
            "repositories": sorted({
                event["repository"] for event in session
            })
        })

    return {
        "total_sessions": len(sessions),
        "single_event_sessions": single_event_sessions,
        "sessions_with_duration": len(durations),
        "session_gap_minutes": SESSION_GAP_MINUTES,
        "average_session_duration_minutes": (
            round(sum(durations) / len(durations), 2)
            if durations else None
        ),
        "longest_session_duration_minutes": (
            max(durations) if durations else None
        ),
        "sessions": session_details
    }


def main():
    if len(sys.argv) != 2:
        print("Usage: python -m backend.scripts.github_flow <username>")
        return

    username = sys.argv[1]
    data_dir = Path("data")

    input_file = data_dir / f"{username}_normalized_events.json"
    output_file = data_dir / f"{username}_flow_sessions.json"

    if not input_file.exists():
        print(f"Normalized data not found: {input_file}")
        return

    with open(input_file, "r", encoding="utf-8") as file:
        events = json.load(file)

    summary = generate_session_summary(events)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("Activity session analysis completed!")
    print(f"Developer: {username}")
    print(f"Total sessions: {summary['total_sessions']}")
    print(f"Single-event sessions: {summary['single_event_sessions']}")
    print(f"Sessions with duration: {summary['sessions_with_duration']}")
    print(
        "Average session duration: "
        f"{summary['average_session_duration_minutes']}"
    )
    print(
        "Longest session duration: "
        f"{summary['longest_session_duration_minutes']}"
    )
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    main()
