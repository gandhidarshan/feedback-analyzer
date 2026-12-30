# Feedback Analyzer

A small FastAPI service that uses Google Gemini to classify a feedback message as positive, negative, or neutral, assign it a score from 1 to 10, and save the result in a local SQLite database.

## Requirements

- Python 3.15 or newer
- [uv](https://docs.astral.sh/uv/)
- A Google Gemini API key

## Setup

Install the project dependencies:

```powershell
uv sync
```

Create a `.env` file in the project root and set the API key:

```dotenv
GEMINI_API_KEY=your_gemini_api_key
```

The application reads the Gemini API key from `GEMINI_API_KEY`.

## Run the API

Start the development server from the project root:

```powershell
uv run uvicorn main:fastapi --reload
```
OR
```powershell
python -m uv run uvicorn main:fastapi --reload
```

The service will be available at `http://127.0.0.1:8000`. FastAPI's interactive API documentation is at `http://127.0.0.1:8000/docs`.

## Endpoints

### `GET /test`

Health check response:

```json
{"message":"Hello World"}
```

### `POST /feedback`

Submit feedback as JSON:

```json
{"text":"The support team was quick and helpful."}
```

The response contains a sentiment label and a rating from 1 (very bad) to 10 (very good):

```json
{"label":"positive","rating":9}
```

Each submitted review is also inserted into `feedback.db` in the current working directory. The SQLite `review` table stores an auto-incremented `id`, the `label`, original feedback `text`, and numeric `score`.

### `GET /feedback`

Returns all saved reviews in ID order. Each item includes the review ID, sentiment label, original text, and rating:

```json
[
  {
    "label": "positive",
    "rating": 9,
    "id": 1,
    "text": "The support team was quick and helpful."
  }
]
```

## Project files

- `main.py` — FastAPI application and Gemini request handling
- `database.py` — SQLite table creation and review persistence
- `pyproject.toml` — Project metadata and dependencies
