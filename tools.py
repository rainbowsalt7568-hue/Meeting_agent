import json
import os
import uuid
from datetime import datetime

os.makedirs("output", exist_ok=True)
TASKS_FILE = "output/tasks.json"
EVENTS_FILE = "output/calendar.json"

CALL_LOG = []   # records every tool call so the UI can show it


def _append(path: str, record: dict) -> None:
    data = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    data.append(record)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def create_task(title: str, owner: str, due_date: str, priority: str) -> dict:
    """Create a task in the task tracker.

    Args:
        title: Short description of the task.
        owner: Person responsible, or "unassigned" if nobody was named.
        due_date: Due date as YYYY-MM-DD, or "none" if there is no deadline.
        priority: One of high, medium, low.
    """
    record = {"id": str(uuid.uuid4())[:8], "title": title, "owner": owner,
              "due_date": due_date, "priority": priority,
              "created_at": datetime.now().isoformat(timespec="seconds")}
    _append(TASKS_FILE, record)
    CALL_LOG.append(f"create_task -> {title} | owner: {owner} | due: {due_date}")
    return {"status": "created", "task_id": record["id"]}


def create_calendar_event(title: str, date: str, attendees: str) -> dict:
    """Create a calendar event for a deadline or follow-up.

    Args:
        title: Event title.
        date: Event date as YYYY-MM-DD.
        attendees: Comma-separated names, or "none".
    """
    record = {"id": str(uuid.uuid4())[:8], "title": title, "date": date,
              "attendees": attendees}
    _append(EVENTS_FILE, record)
    CALL_LOG.append(f"create_calendar_event -> {title} | date: {date}")
    return {"status": "created", "event_id": record["id"]}