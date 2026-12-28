# Health Voice Assistant

A simple AI agent you can talk or type to. It answers basic health questions, saves notes and adds reminders.

## Features

- Voice and text input
- Text and voice replies
- Save notes and reminders, and view them
- Remembers the current conversation

## Tech Stack

Python, Streamlit, LangChain, LangGraph, Groq (GPT-OSS 20B, Whisper), Neon PostgreSQL, gTTS

## How It Works

Voice → Whisper (text) → AI agent → tool or answer → text reply → gTTS (voice)

## Project Structure

```
├── app.py              # Streamlit UI
├── agent/
│   ├── workflow.py     # Agent setup
│   └── tools.py        # Note and reminder tools
├── database/db.py      # Database connection and queries
├── pipeline/voice.py   # Speech-to-text and text-to-speech
└── requirements.txt
```

## Limitations

- Reminders are saved but do not send alerts.
- There is no login

## Disclaimer

This app gives general health information only. It is not medical advice or a diagnosis.
