from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .models import AskIn, NoteIn
from .retrieval import chunk_text, top_matches

app = FastAPI(title="RAG Notes Assistant")

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

knowledge_base: list[dict] = []


@app.get("/")
async def root() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/health")
async def health() -> dict:
    return {"status": "ok", "notes_indexed": len({item["title"] for item in knowledge_base})}


@app.post("/api/notes")
async def create_note(payload: NoteIn) -> dict:
    chunks = chunk_text(payload.content)
    for index, chunk in enumerate(chunks, start=1):
        knowledge_base.append(
            {
                "title": payload.title,
                "chunk": chunk,
                "chunk_id": index,
            }
        )

    return {"message": "Note indexed successfully.", "chunks_added": len(chunks)}


@app.post("/api/ask")
async def ask_question(payload: AskIn) -> dict:
    matches = top_matches(payload.question, knowledge_base)

    if not matches:
        return {
            "answer": "I could not find relevant context yet. Add notes first, then ask again.",
            "matches": [],
        }

    evidence = " ".join(match["chunk"] for match in matches[:2])
    answer = (
        "Based on the indexed notes, the most relevant context suggests: "
        f"{evidence[:320].strip()}..."
    )
    return {"answer": answer, "matches": matches}
