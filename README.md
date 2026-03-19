# SimpleAgent

A basic FastAPI project with a LangGraph-based conversational agent.

## Prerequisites

- Python 3.10+
- pip

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Activate virtual environment

#### Windows (PowerShell)

```bash
venv\Scripts\Activate
```

#### Windows (CMD)

```bash
venv\Scripts\activate.bat
```

#### macOS / Linux

```bash
source venv/bin/activate
```

---

## Run the Server

Start the FastAPI server:

```bash
python main.py
```

The server will run at:

```
http://localhost:8000
```

API documentation (Swagger UI):

```
http://localhost:8000/docs
```

---

## Testing the Agent

You can test the agent in two ways:

### Option 1 — Using API Docs

Open in browser:

```
http://localhost:8000/docs
```

Use the available endpoints to interact with the agent.

---

### Option 2 — Run Test Script

From the project root directory:

```bash
python -m test.test_agent
```

---

## Notes

- Ensure the virtual environment is activated before running commands.
- Make sure required environment variables (e.g., API keys) are set in `.env`.