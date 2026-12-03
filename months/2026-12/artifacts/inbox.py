"""Offline starter: idempotent intake and proposal validation."""
import hashlib
import json
import sqlite3
import sys
from pathlib import Path

def ingest(db, texts):
    db.execute("CREATE TABLE IF NOT EXISTS items (digest TEXT PRIMARY KEY, text TEXT NOT NULL, proposal TEXT)")
    with db:
        for text in texts:
            if not isinstance(text, str) or not text.strip():
                raise ValueError("empty or invalid input")
            digest = hashlib.sha256(text.encode()).hexdigest()
            db.execute("INSERT OR IGNORE INTO items(digest,text) VALUES (?,?)", (digest,text))

def valid_proposal(text, proposal):
    return (isinstance(proposal, dict)
            and set(proposal) == {"topic","action","quote"}
            and all(isinstance(v,str) and v.strip() for v in proposal.values())
            and proposal["quote"] in text)

if __name__ == "__main__":
    with sqlite3.connect(sys.argv[1]) as db:
        ingest(db, json.loads(Path(sys.argv[2]).read_text()))
        print(db.execute("SELECT count(*), count(proposal) FROM items").fetchone())
