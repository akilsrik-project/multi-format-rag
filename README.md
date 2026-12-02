# Multi-Format Ingestion (Task 1)

## What this project does
Reads 4 types of files, adds metadata to every chunk, skips unchanged files, and runs ingestion in the background through an API.

## Files
- `src/loader.py`: one `load_document(path)` for DOCX, PDF and XLSX. It returns `{text, source, page_or_section}` items.
- `src/ingest.py`: adds metadata, checks file hashes, and saves chunks to `data/chunks`.
- `src/api.py`: FastAPI app. `POST /ingest` returns a task id immediately. `GET /tasks/{task_id}` shows the status.
- `src/create_*.py`: small scripts that made my sample files.

## Decisions
- **OCR fallback:** if a PDF page has no text, the page is turned into an image and read with Tesseract. These pages are marked `(OCR)`.
- **Excel:** each row becomes one chunk, with the sheet name and row number as the section.
- **Metadata:** every chunk has source, page_or_section, created_date, last_synced_at and allowed_roles. `employee_data.xlsx` is HR only.
- **Hashing:** a SHA-256 hash of each file is saved in `data/index_state.json`. A file is indexed again only if its hash changes.
- **Queue:** I used FastAPI BackgroundTasks as a simple queue, because Celery and Redis are hard to set up on Windows. The task allows a simple queue.

## How to run
1. Install: `pip install python-docx pypdf pymupdf pytesseract pillow openpyxl fastapi uvicorn`
2. Install Tesseract OCR on Windows.
3. Ingest files: `python src/ingest.py`
4. Start the API: `uvicorn api:app --app-dir src`
5. Open `http://127.0.0.1:8000/docs` to try `POST /ingest`.

## Results
- Run 1: indexed 4 files, 12 chunks
- Run 2: 4 unchanged -> skipped
- Run 3 (1 file changed): re-indexed 1 file

## Task 2: Hybrid Search and Reranking
Run: `python src/evaluate.py`

Files: `src/search.py` (BM25, vector, hybrid with RRF, cross-encoder reranker),
`src/evaluate.py` (10 questions, hit rate @3).

Results (96 chunks):
- Hit rate @3: BM25 9/10 | Vector 9/10 | Hybrid 10/10 | Hybrid + rerank 10/10

Notes:
- BM25 is strong on exact codes like POL-204 and weak when the question
  uses different words than the document.
- Vector search handles paraphrased questions but can miss exact codes.
- RRF combines both rankings, so hybrid covers both cases.
- The reranker (top 20 in, top 5 out) re-scores candidates with a cross-encoder.