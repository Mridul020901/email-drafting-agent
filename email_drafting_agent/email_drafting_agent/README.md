# MChat

An email drafting assistant with a Streamlit chat interface and a command-line mode.

## Features
- Generates a subject and complete email body.
- Supports professional, formal, friendly, polite, and concise tones.
- Revises drafts using follow-up instructions.
- Uses placeholders rather than inventing missing facts.
- Does not access an inbox or send emails.

## Requirements
- Python 3.10+
- Internet connection
- OpenRouter API key.
- Model/provider usage may have costs or limits; check current account pricing and usage.

## Windows setup
1. Extract the ZIP and open the `email_drafting_agent` folder in VS Code.
2. Open Terminal > New Terminal.
3. Create a virtual environment:
   `py -m venv .venv`
4. Activate it:
   `.venv\\Scripts\\activate`
5. Install dependencies:
   `python -m pip install -r requirements.txt`
6. If `.env` does not already exist, create it:
   `Copy-Item .env.example .env`
7. Open `.env`, add `OPENROUTER_API_KEY` and `OPENROUTER_MODEL` from `.env.example`, replace the key placeholder with your rotated OpenRouter key, and save. Keep it private.
8. Start the MChat interface:
   `streamlit run streamlit_app.py`

To use the command-line interface instead, run:
`python main.py`

If PowerShell blocks activation, run:
` .\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt`
then:
` .\\.venv\\Scripts\\python.exe -m streamlit run streamlit_app.py`

## Example
User: Draft a polite email to my manager asking for leave tomorrow due to personal work.

The agent returns a subject and a complete email. Then enter:
`Make it shorter and more formal.`
It will revise the current draft.

Use `/new` to start another email and `/quit` to exit.

## Configuration
`.env` contains:
- `OPENROUTER_API_KEY`: your private OpenRouter API key.
- `OPENROUTER_MODEL`: a chat-completion model available through OpenRouter. Defaults to `nvidia/nemotron-3.5-super-vl:free`; availability can change.

Use `.env.example` as a template. Never commit `.env` or share your API key.

Create an API key and check model availability and pricing at https://openrouter.ai/.

## Structure
```text
email_drafting_agent/
├── streamlit_app.py
├── email_agent/
│   ├── __init__.py
│   ├── agent.py
│   └── config.py
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## How it works
`streamlit_app.py` provides the MChat browser interface, while `main.py` handles
the terminal conversation. `config.py` loads settings from `.env`. `agent.py`
sends the system prompt and conversation history to the OpenRouter
chat-completion API and returns the generated draft.
