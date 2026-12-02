import hashlib
import json
from datetime import datetime
from pathlib import Path

from loader import load_document

BASE_FOLDER = Path(__file__).parent.parent
DOCUMENTS_FOLDER = BASE_FOLDER / "documents"
DATA_FOLDER = BASE_FOLDER / "data"
CHUNKS_FOLDER = DATA_FOLDER / "chunks"
STATE_FILE = DATA_FOLDER / "index_state.json"

SUPPORTED = [".docx", ".pdf", ".xlsx"]
HR_ONLY = ["employee_data.xlsx"]


def file_hash(path):
    sha = hashlib.sha256()
    with open(path, "rb") as f:
        sha.update(f.read())
    return sha.hexdigest()


def load_state():
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {}


def save_state(state):
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def add_metadata(items, path):
    created = datetime.fromtimestamp(path.stat().st_ctime).isoformat(timespec="seconds")
    synced = datetime.now().isoformat(timespec="seconds")

    if path.name in HR_ONLY:
        roles = ["hr"]
    else:
        roles = ["employee", "hr"]

    chunks = []
    for item in items:
        chunk = dict(item)
        chunk["created_date"] = created
        chunk["last_synced_at"] = synced
        chunk["allowed_roles"] = roles
        chunks.append(chunk)

    return chunks

def split_item(item, max_chars=300, overlap=50):
    text = item["text"]
    if len(text) <= max_chars:
        return [item]
    parts = []
    start = 0
    n = 1
    while start < len(text):
        part = dict(item)
        part["text"] = text[start:start + max_chars]
        part["page_or_section"] = f'{item["page_or_section"]}, part {n}'
        parts.append(part)
        start += max_chars - overlap
        n += 1
    return parts
def ingest_all():
    CHUNKS_FOLDER.mkdir(parents=True, exist_ok=True)
    state = load_state()

    indexed_files = 0
    skipped_files = 0
    total_chunks = 0

    for path in sorted(DOCUMENTS_FOLDER.iterdir()):
        if path.suffix.lower() not in SUPPORTED:
            continue

        current_hash = file_hash(path)
        old = state.get(path.name)

        if old and old["hash"] == current_hash:
            skipped_files += 1
            print("skipped (unchanged):", path.name)
            continue

        items = load_document(path)
        items = [p for item in items for p in split_item(item)]
        chunks = add_metadata(items, path)

        out_file = CHUNKS_FOLDER / f"{path.name}.json"
        out_file.write_text(json.dumps(chunks, indent=2), encoding="utf-8")

        state[path.name] = {"hash": current_hash, "chunks": len(chunks)}
        indexed_files += 1
        total_chunks += len(chunks)
        print("indexed:", path.name, "->", len(chunks), "chunks")

    save_state(state)

    if indexed_files == 0:
        summary = f"{skipped_files} unchanged -> skipped"
    else:
        summary = f"indexed {indexed_files} files, {total_chunks} chunks, skipped {skipped_files}"

    print(summary)
    return summary


if __name__ == "__main__":
    ingest_all()