import os

import psycopg
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI(title="prlab-demo-app")

PR_NUMBER = os.environ.get("PR_NUMBER", "0")
GIT_SHA = os.environ.get("GIT_SHA", "unknown")
NODE_TYPE = os.environ.get("NODE_TYPE", "on-demand")
NODE_NAME = os.environ.get("NODE_NAME", "unknown")
POD_NAME = os.environ.get("POD_NAME", "unknown")
DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://prlab:prlab@localhost:5432/prlab")


class NoteIn(BaseModel):
    text: str


def db_connect():
    return psycopg.connect(DATABASE_URL)


@app.get("/", response_class=HTMLResponse)
def health():
    try:
        with db_connect() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                db_ok = cur.fetchone() == (1,)
    except Exception as exc:  # noqa: BLE001 - health page reports any DB failure verbatim
        db_ok = f"error: {exc}"

    return f"""
    <html>
      <head><title>prlab preview pr-{PR_NUMBER}</title></head>
      <body style="font-family: monospace">
        <h1>prlab preview environment</h1>
        <ul>
          <li>PR number: {PR_NUMBER}</li>
          <li>Git SHA: {GIT_SHA}</li>
          <li>Node type: {NODE_TYPE}</li>
          <li>Node name: {NODE_NAME}</li>
          <li>Pod name: {POD_NAME}</li>
          <li>Database reachable: {db_ok}</li>
        </ul>
      </body>
    </html>
    """


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/notes")
def list_notes():
    with db_connect() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, text, created_at FROM notes ORDER BY id DESC")
            rows = cur.fetchall()
    return [{"id": r[0], "text": r[1], "created_at": r[2].isoformat()} for r in rows]


@app.post("/notes")
def create_note(note: NoteIn):
    with db_connect() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO notes (text) VALUES (%s) RETURNING id, text, created_at",
                (note.text,),
            )
            row = cur.fetchone()
        conn.commit()
    return {"id": row[0], "text": row[1], "created_at": row[2].isoformat()}
