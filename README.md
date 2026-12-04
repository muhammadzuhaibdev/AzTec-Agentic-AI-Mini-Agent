# Poetry + Gemini Agent SDK + MongoDB CRUD

A small, professionally organized teaching project. Students can learn how to
separate configuration, database connection, tools, instructions, and the
application entry point.

## Structure

```text
poetry-mongodb-crud-agent/
├── config/
│   ├── __init__.py
│   ├── settings.py
│   └── database.py
├── tools/
│   ├── __init__.py
│   └── student_tools.py
├── instructions/
│   └── student_agent.md
├── main.py
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

## Setup

1. Install Poetry.
2. Open a terminal in this project folder.
3. Install project dependencies:

   ```bash
   poetry install
   ```

4. Copy `.env.example` to `.env` and enter your API key and MongoDB URI.
5. Run the app:

   ```bash
   poetry run python main.py
   ```

## Example prompts

- Add a student named Ali, email ali@example.com, course Python.
- Find students enrolled in Python.
- Update ali@example.com course to FastAPI.
- Delete the student with email ali@example.com.

The agent's instructions require clear user confirmation before deletion.

## Why this structure?

- `config/settings.py`: loads environment variables.
- `config/database.py`: creates MongoDB client and exposes the collection.
- `tools/student_tools.py`: CRUD functions decorated as Agent SDK tools.
- `instructions/student_agent.md`: agent behavior/instructions in a separate prompt file.
- `main.py`: creates Gemini client, model, Agent, and runs the input loop.

Keep secrets in `.env`; never commit it. `.env.example` is safe to share because it contains placeholders.
