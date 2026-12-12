import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from schemas import MeetingSummary

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEN_MODEL", "gemini-3.5-flash-lite")

SYSTEM_PROMPT = """You extract structured information from meeting transcripts.
Rules:
- Only include information that is explicitly stated in the transcript.
- If no owner is named for an action item, set owner to null. Never guess an owner.
- If no deadline is stated, set deadline to null. Never invent one.
- Convert relative dates (Friday, next week) to YYYY-MM-DD using the meeting date given.
- Decisions are things the group agreed on. Action items are tasks someone must do.
- Risks are problems or threats mentioned (breakdowns, delays, safety issues).
- Set priority high for urgent, safety or production-stopping items, otherwise medium or low.
"""


def extract_meeting(transcript: str, meeting_date: str) -> MeetingSummary:
    last_error = None
    for attempt in range(4):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=f"Meeting date: {meeting_date}\n\nTranscript:\n{transcript}",
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    response_mime_type="application/json",
                    response_schema=MeetingSummary,
                    temperature=0,
                ),
            )
            return MeetingSummary.model_validate_json(response.text)
        except Exception as e:
            last_error = e
            print(f"Attempt {attempt + 1} failed: {str(e)[:200]}")
            time.sleep(10)
    raise RuntimeError(f"Extraction failed after 4 attempts: {last_error}")