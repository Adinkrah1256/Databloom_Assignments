# Assignment API — Week 2 Take-Home

A small FastAPI service for tracking assignments. Data is stored **in memory** — it resets each time the server restarts.

## What it does

- `GET /assignments` — list all assignments
- `GET /assignments/{id}` — get one assignment
- `POST /assignments` — create an assignment
- `DELETE /assignments/{id}` — delete an assignment
- Validation: `title` must be 3–100 characters, `due_date` is required
- A real `404` for a missing assignment; a real `422` for invalid input

## How to install

```
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Mac/Linux

pip install -r requirements.txt
```

## How to run

```
fastapi dev main.py
```

Then open **http://127.0.0.1:8000/docs**.

## Example request

```
curl -X POST http://127.0.0.1:8000/assignments \
  -H "Content-Type: application/json" \
  -d '{"title": "Build CRUD API", "due_date": "2026-09-01", "done": false}'
```
