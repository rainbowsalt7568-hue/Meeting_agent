# Meeting Notes to Action Items

A small web app that reads a meeting transcript and pulls out the decisions, action items (with owner, deadline and priority) and risks. It then runs an agent that creates a task and a calendar event for each action item. I built it with the Gemini API and Gradio, and I tested it on five transcripts that I wrote myself.

I tried it on shift-handover meetings from a factory, since I'm studying industrial engineering, but it works on any meeting text.

## How it works

1. The transcript and the meeting date go to Gemini (`gemini-3.5-flash-lite`) with a system prompt and a Pydantic schema. The model has to return JSON in that shape, and the app validates it.
2. The prompt tells the model to leave owner and deadline empty when the transcript doesn't state them, and to convert words like "Friday" into dates using the meeting date.
3. A second call gives the model two tools, `create_task` and `create_calendar_event`, and lets it decide which to call. The tools are mocks that write to `output/tasks.json` and `output/calendar.json`.
4. Gradio shows the decisions, a table of action items, a table of risks, the raw JSON and a log of the tool calls.

## Run it yourself

You need Python 3.10 or newer and a Gemini API key.

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a file named `.env` in the project folder:

```
GEMINI_API_KEY=your_key_here
GEN_MODEL=gemini-3.5-flash-lite
```

Then start the app with `python app.py` and open http://127.0.0.1:7860. Paste a transcript, set the meeting date, and click Analyze meeting.

## Files

- `schemas.py` defines the output structure
- `extractor.py` extracts structured data from a transcript
- `tools.py` holds the two mock tools
- `agent.py` lets the model call the tools
- `app.py` is the Gradio interface
- `evaluate.py` runs the test transcripts in `samples/`

## Testing

`evaluate.py` runs five transcripts and checks each expected action item for the right owner and deadline. I wrote the expected answers before running them. The transcripts cover a normal factory meeting, unclear owners, a task shared by two people, a meeting with no action items, and a mix of English and Roman Urdu.

| Transcript | Expected items | Found | Owner and deadline correct |
|---|---|---|---|
| shift_meeting | 3 | 3 | 3 of 3 |
| unclear_owners | 3 | 2 | 2 of 2 |
| shared_task | 2 | 2 | 2 of 2 |
| no_actions | 0 | 0 | not applicable |
| mixed_language | 2 | 2 | 2 of 2 |

Overall 9 of 10 expected items were found, and every item it found had the right owner and deadline. On the transcript with no action items it returned nothing. When nobody was named for a task (the supplier follow-up, the bearing order) it left the owner empty instead of guessing.

### Where it went wrong

- In `unclear_owners` it skipped "We should probably get it checked soon" about a noisy conveyor belt. That line is a suggestion rather than a clear task, so I count it as a borderline miss, but a person might still want it in the list.
- The model gave a slightly different answer between runs even with temperature set to 0. In `shared_task` the owner came back as "Noor and Imran" once and "Imran and Noor" another time. In `mixed_language` the same task was worded "quality report bhej degi" in one run and "Quality report bhejni hai" in another. The facts stayed the same, but it means test checks can't compare exact text.
- In one early run "next Wednesday" came back as 2026-12-24, which is a Thursday. That run used the wrong test file, and I did not see the error again in later runs, so I can't say how often it happens. Date conversion is the part I'd check first.
- The Gemini API returned a 503 "high demand" error during one run. The retry logic in `extractor.py` handled it, but a busy API can slow the app down.

### Limits of these tests

Five short transcripts is a small test set. The checker matches tasks by a keyword, so it can report a miss when the model only worded a task differently. The tools are mocks, so nothing is sent to a real calendar or task tracker.

## Possible next steps

- Test more transcripts, especially longer ones and ones that use dates like "end of the month".
- Check dates in code after the model answers, for example by confirming that a weekday matches its date.
- Connect a real calendar or task API in place of the mock tools.