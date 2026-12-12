from extractor import extract_meeting

TESTS = [
    {"file": "samples/shift_meeting.txt", "date": "2026-12-14", "expected": [
        {"keyword": "sensor", "owner": "sara", "deadline": "2026-12-16"},
        {"keyword": "roster", "owner": "usman", "deadline": "2026-12-18"},
        {"keyword": "supplier", "owner": None, "deadline": None}]},
    {"file": "samples/unclear_owners.txt", "date": "2026-12-15", "expected": [
        {"keyword": "conveyor", "owner": None, "deadline": None},
        {"keyword": "bearing", "owner": None, "deadline": None},
        {"keyword": "budget", "owner": "bilal", "deadline": "2026-12-17"}]},
    {"file": "samples/shared_task.txt", "date": "2026-12-16", "expected": [
        {"keyword": "evacuation", "owner": "noor", "deadline": "2026-12-23"},
        {"keyword": "cop", "owner": "noor", "deadline": "2026-12-18"}]},
    {"file": "samples/no_actions.txt", "date": "2026-12-17", "expected": []},
    {"file": "samples/mixed_language.txt", "date": "2026-12-18", "expected": [
        {"keyword": "oil", "owner": "saad", "deadline": "2026-12-21"},
        {"keyword": "report", "owner": "zara", "deadline": "2026-12-23"}]},
]

for test in TESTS:
    with open(test["file"], encoding="utf-8") as f:
        summary = extract_meeting(f.read(), test["date"])
    items = summary.action_items
    print(f"\n{test['file']}: expected {len(test['expected'])} items, got {len(items)}")
    for i in items:
        print(f"   found: {i.task} | owner={i.owner} | deadline={i.deadline}")
    for exp in test["expected"]:
        match = next((i for i in items if exp["keyword"] in i.task.lower()), None)
        if match is None:
            print(f"  MISSED: {exp['keyword']}")
            continue
        owner = match.owner.lower() if match.owner else None
        if exp["owner"] is None:
            owner_ok = owner is None
        else:
            owner_ok = owner is not None and exp["owner"] in owner
        deadline_ok = match.deadline == exp["deadline"]
        print(f"  {exp['keyword']}: owner {'OK' if owner_ok else 'WRONG (' + str(match.owner) + ')'}, "
              f"deadline {'OK' if deadline_ok else 'WRONG (' + str(match.deadline) + ')'}")