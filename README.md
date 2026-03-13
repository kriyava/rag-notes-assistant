# RAG Notes Assistant

A lightweight starter project that demonstrates a Retrieval-Augmented Generation style workflow with FastAPI and a simple browser UI.

## Why this project

This repo is designed to be easy to understand, easy to extend, and useful as a portfolio piece. It ingests local text notes, chunks them, scores the most relevant sections, and returns an answer grounded in retrieved context.

## Features

- Upload plain text notes
- Chunk and index notes in memory
- Retrieve relevant context with a simple scoring function
- Answer questions with cited snippets
- Clean frontend for demos and learning

## Tech Stack

- Python 3.11+
- FastAPI
- Uvicorn
- Vanilla HTML, CSS, and JavaScript

## Project Structure

```text
rag-notes-assistant/
├── app/
│   ├── main.py
│   ├── retrieval.py
│   └── models.py
├── static/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── requirements.txt
└── README.md
```

## Run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000`.

## API

- `POST /api/notes`
  Adds a note to the in-memory knowledge base.
- `POST /api/ask`
  Returns a grounded answer plus supporting chunks.

## Example note

```text
Retrieval augmented generation improves answers by searching relevant context before drafting a response.
```

## Future Improvements

- Vector database support
- PDF and Markdown ingestion
- OpenAI response generation
- Persistent storage

## License

MIT
