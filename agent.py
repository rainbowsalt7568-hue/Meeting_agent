import json
from google.genai import types
from extractor import client, MODEL
from schemas import MeetingSummary
from tools import create_task, create_calendar_event, CALL_LOG

AGENT_PROMPT = """You are a meeting assistant with two tools: create_task and create_calendar_event.
Rules:
- Call create_task once for EVERY action item.
- Call create_calendar_event only for action items that have a deadline.
- Use "unassigned" if owner is null and "none" if deadline is null.
- Do not create anything that is not in the list you are given.
- When finished, reply with a one-sentence summary of what you created.
"""


def run_agent(summary: MeetingSummary) -> str:
    CALL_LOG.clear()
    items = [a.model_dump() for a in summary.action_items]
    if not items:
        return "No action items, so no tools were called."
    response = client.models.generate_content(
        model=MODEL,
        contents="Action items:\n" + json.dumps(items, indent=2),
        config=types.GenerateContentConfig(
            system_instruction=AGENT_PROMPT,
            tools=[create_task, create_calendar_event],
            temperature=0,
        ),
    )
    log = "\n".join(CALL_LOG) if CALL_LOG else "No tools were called."
    return f"{log}\n\n{response.text}"