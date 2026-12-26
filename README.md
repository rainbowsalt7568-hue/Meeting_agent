<div align="center">

# 📝 Meeting Notes to Action Items

**Turn a messy meeting transcript into clear decisions, tasks and risks.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?logo=googlegemini&logoColor=white)
![Gradio](https://img.shields.io/badge/Gradio-F97316?logo=gradio&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?logo=pydantic&logoColor=white)

[Features](#-features) • [How it works](#-how-it-works) • [Setup](#-setup) • [Usage](#-usage)

</div>

---

## ✨ Features

| | Feature | What it does |
|---|---|---|
| ✅ | **Decisions** | Lists what the group agreed on |
| 📌 | **Action items** | Task, owner, deadline and priority |
| ⚠️ | **Risks** | Flags problems with a severity level |
| 🙅 | **No guessing** | Tells the model not to invent owners or deadlines |
| 📅 | **Smart dates** | Converts “Friday” into `YYYY-MM-DD` |
| 🤖 | **Agent tools** | Creates tasks and calendar events |

> The task and calendar tools are mock tools. They save to local JSON files and do not connect to a real calendar or task tracker.

## 🔧 How it works

```mermaid
flowchart TD
    A[📄 Transcript + date] --> B[🔍 Gemini extraction]
    B --> C[🧩 Pydantic validation]
    C --> D[🖥️ Gradio results]
    C --> E[🤖 Tool-calling agent]
    E --> F[📌 tasks.json]
    E --> G[📅 calendar.json]
```

## 🚀 Setup

You need Python and a Gemini API key.

```bash
git clone https://github.com/rainbowsalt7568-hue/Meeting_agent.git
cd Meeting_agent
pip install -r requirements.txt
```

Create a `.env` file in the project folder:

```
GEMINI_API_KEY=your_api_key_here
# Optional: choose a different model
# GEN_MODEL=gemini-3.5-flash-lite
```

## 💻 Usage

```bash
python app.py
```

Open the local address shown in the terminal, paste a transcript, check the meeting date and click **Analyze meeting**.

Tasks are saved to `output/tasks.json` and calendar events to `output/calendar.json`.

## 🧪 Evaluation

```bash
python evaluate.py
```

This runs the extraction on the five transcripts in `samples/` and compares action items, owners and deadlines with the expected values. The samples cover a shift meeting, unclear owners, shared tasks, a meeting with no actions and mixed language.

## 📂 Project structure

```
app.py           Web interface
agent.py         Tool-calling agent
extractor.py     Transcript extraction
schemas.py       Data models
tools.py         Mock task and calendar tools
evaluate.py      Extraction tests
samples/         Example transcripts
requirements.txt Dependencies
```

## 🚧 Limitations

- Results depend on the model and should be checked by a person.
- Running the same meeting again adds duplicate tasks and events.
- The evaluation does not test the agent’s tool calls.
