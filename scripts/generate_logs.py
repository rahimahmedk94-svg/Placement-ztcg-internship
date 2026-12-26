"""Deterministic synthetic SIEM log generator."""
import argparse
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Fixed start time: har run par same timestamps
BASE_TIME = datetime(2026, 1, 1, tzinfo=timezone.utc)
# Fake users aur documentation ke liye reserved IP addresses
USERS = ["user_001", "user_002", "user_003", "admin_001"]
IP_ADDRESSES = ["192.0.2.10", "198.51.100.20", "203.0.113.30"]

# Har event type ki fixed details
EVENT_DETAILS = {
    "api_request": {"method": "GET", "endpoint": "/api/profile",
                    "status_code": 200, "outcome": "success"},
    "login_failure": {"method": "POST", "endpoint": "/api/login",
                      "status_code": 401, "outcome": "failure",
                      "reason": "invalid_credentials"},
    "idor_probe": {"method": "GET", "endpoint": "/api/users/other-user",
                   "status_code": 403, "outcome": "blocked",
                   "reason": "authorization_denied"},
}
WEIGHTS = [60, 25, 15]  # probability, upar wale order mein


def generate_event(event_id, rng):
    """Ek synthetic event banata hai."""
    event_type = rng.choices(list(EVENT_DETAILS), weights=WEIGHTS, k=1)[0]
    return {
        "event_id": event_id,
        "timestamp": (BASE_TIME + timedelta(seconds=event_id)).isoformat(),
        "source_ip": rng.choice(IP_ADDRESSES),
        "user_id": rng.choice(USERS),
        "event_type": event_type,
        "source": "synthetic-siem-generator",
        **EVENT_DETAILS[event_type],
    }


def generate_logs(count, seed):
    """Same count aur seed par same events return karta hai."""
    rng = random.Random(seed)
    return [generate_event(i, rng) for i in range(1, count + 1)]


def main():
    parser = argparse.ArgumentParser(description="Generate synthetic SIEM logs.")
    parser.add_argument("--count", type=int, default=100)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path,
                        default=Path("logs/security_events.jsonl"))
    args = parser.parse_args()

    if args.count < 1:
        parser.error("--count must be at least 1")

    events = generate_logs(args.count, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as file:
        for event in events:
            file.write(json.dumps(event) + "\n")

    print(f"Generated {len(events)} events.")
    print(f"Output: {args.output}")


if __name__ == "__main__":
    main()