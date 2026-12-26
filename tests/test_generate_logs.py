import json

from scripts.generate_logs import generate_logs


def test_event_count():
    assert len(generate_logs(20, 42)) == 20


def test_same_seed_same_events():
    assert generate_logs(50, 42) == generate_logs(50, 42)


def test_different_seed_different_events():
    assert generate_logs(50, 42) != generate_logs(50, 99)


def test_event_ids_unique():
    ids = [e["event_id"] for e in generate_logs(100, 42)]
    assert len(ids) == len(set(ids))


def test_idor_events_blocked():
    idor = [e for e in generate_logs(500, 42) if e["event_type"] == "idor_probe"]
    assert idor
    assert all(e["status_code"] == 403 and e["outcome"] == "blocked" for e in idor)


def test_json_round_trip():
    for event in generate_logs(10, 42):
        assert json.loads(json.dumps(event)) == event