from datetime import date
import gradio as gr
import pandas as pd
from extractor import extract_meeting
from agent import run_agent


def process(transcript, meeting_date, run_tools):
    if not transcript.strip():
        return "Please paste a transcript.", None, None, "", ""
    try:
        summary = extract_meeting(transcript, meeting_date)
        decisions = "\n".join(f"- {d}" for d in summary.decisions) or "No decisions found."
        actions = pd.DataFrame(
            [a.model_dump() for a in summary.action_items],
            columns=["task", "owner", "deadline", "priority"])
        risks = pd.DataFrame(
            [r.model_dump() for r in summary.risks], columns=["issue", "severity"])
        log = run_agent(summary) if run_tools else "Tools were not run."
        return decisions, actions, risks, summary.model_dump_json(indent=2), log
    except Exception as e:
        return f"Error: {e}", None, None, "", ""


with gr.Blocks(title="Meeting Notes to Action Items") as demo:
    gr.Markdown("# Meeting Notes to Action Items\nPaste a transcript. The AI extracts decisions, action items and risks, then creates tasks and calendar events.")
    with gr.Row():
        transcript = gr.Textbox(lines=14, label="Meeting transcript")
        with gr.Column():
            meeting_date = gr.Textbox(value=str(date.today()), label="Meeting date (YYYY-MM-DD)")
            run_tools = gr.Checkbox(value=True, label="Create tasks and calendar events (mock tools)")
            btn = gr.Button("Analyze meeting", variant="primary")
    decisions = gr.Textbox(label="Decisions", lines=4)
    actions = gr.Dataframe(label="Action items")
    risks = gr.Dataframe(label="Risks")
    raw_json = gr.Code(label="Raw JSON", language="json")
    tool_log = gr.Textbox(label="Agent tool calls", lines=6)
    btn.click(process, [transcript, meeting_date, run_tools],
              [decisions, actions, risks, raw_json, tool_log])

if __name__ == "__main__":
    demo.launch()