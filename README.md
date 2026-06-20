# LangGraph Chatbot Starter (React + FastAPI)

This workspace now includes a starter full-stack setup:

- `backend/`: FastAPI API that runs a LangGraph chatbot node
- `frontend/`: React (Vite) chat UI that calls the API

## 1) Backend setup

From workspace root:

PowerShell:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Set your `GROQ_API_KEY` in `backend/.env`.

Run API:

```powershell
uvicorn app.main:app --reload --port 8000
```

Health check: `http://localhost:8000/health`

## 2) Frontend setup

In a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## 3) Replace starter graph with your notebook graph

Current graph logic is in:

- `backend/app/langgraph_agent.py`

This file contains a minimal LangGraph node. Replace the `build_graph()` implementation with your current tool-enabled graph from the notebook once you move tool definitions into Python modules.

## API contract

POST `/chat`

Request body:

```json
{
  "session_id": "default",
  "message": "What is the latest AI news?"
}
```

Response body:

```json
{
  "session_id": "default",
  "reply": "...assistant response..."
}
```
