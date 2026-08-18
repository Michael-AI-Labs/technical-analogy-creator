# Technical Analogy Creator

An AI-powered application that turns complex technical concepts into clear, audience-aware analogies.

Built as part of **Michael AI Labs**, this project explores how generative AI can make technical ideas easier to understand by adapting explanations to different audiences.

## What It Does

Enter a technical topic or problem, choose an analogy mode, and the app generates a concise explanation structured as:

1. **Analogy** — a relatable real-world comparison
2. **Mapping** — how the analogy connects to the technical components
3. **Takeaway** — the key idea to remember

## Analogy Modes

The application supports five explanation styles:

* **Beginner** — accessible explanations for people new to the topic
* **Developer** — analogies framed for software developers
* **Architecture** — system-level and architectural perspectives
* **Executive** — concise, business-oriented explanations
* **Story** — narrative-style analogies designed to make concepts memorable

## Tech Stack

* **Python 3.13+**
* **FastAPI** — backend API
* **Streamlit** — local user interface
* **OpenAI Responses API** — analogy generation
* **uv** — environment and dependency management
* **pytest** — testing

## Project Structure

```text
technical-analogy-creator/
├── backend/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── utils/
│   └── main.py
├── frontend/
│   └── streamlit_app.py
├── tests/
├── docs/
├── examples/
├── scripts/
├── pyproject.toml
├── uv.lock
└── README.md
```

## Running Locally

Clone the repository and install the project dependencies with `uv`.

```bash
uv sync
```

### Start the FastAPI backend

From the repository root:

```bash
uv run uvicorn backend.main:app --reload
```

The API will run locally at:

```text
http://127.0.0.1:8000
```

### Start the Streamlit frontend

Open a second terminal from the repository root:

```bash
uv run streamlit run frontend/streamlit_app.py
```

The Streamlit interface communicates with the FastAPI backend locally.

## Environment Variables

The application requires an OpenAI API key.

Keep API credentials in your local environment and **do not commit them to GitHub**.

For example:

```text
OPENAI_API_KEY=your_api_key_here
```

Local `.env` files are excluded through `.gitignore`.

## Example

A user might enter:

```text
A race condition in a multi-agent system
```

and select **Beginner**, **Developer**, **Architecture**, **Executive**, or **Story** mode to receive an analogy tailored to that perspective.

## API

The application exposes an analogy-generation endpoint:

```text
POST /analogy
```

Example request body:

```json
{
  "technical_issue": "A race condition in a multi-agent system",
  "mode": "Developer"
}
```

## Testing

Run the test suite from the repository root:

```bash
uv run pytest
```

## Project Goals

This project demonstrates several practical AI application patterns:

* separating an AI application into frontend and backend layers
* using FastAPI as an API boundary
* integrating the OpenAI Responses API
* creating reusable prompt-generation logic
* adapting AI output for different audiences
* testing and refining a small AI application locally
* packaging the project as a readable technical portfolio example

## Public Demo

A separate OpenAI Site version of the Technical Analogy Creator can be used as a lightweight public demonstration when a shareable live experience is useful.

The GitHub repository remains the primary technical record of the project.

## Status

**Completed portfolio project**

The local FastAPI and Streamlit application is functional, tested, and documented. Public deployment is optional rather than required.

## Michael AI Labs

Technical Analogy Creator is part of **Michael AI Labs**, a collection of practical AI application experiments and portfolio projects.
