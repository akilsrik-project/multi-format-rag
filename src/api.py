import uuid

from fastapi import BackgroundTasks, FastAPI

from ingest import ingest_all

app = FastAPI()

tasks = {}


def run_ingest(task_id):
    tasks[task_id] = {"status": "running"}
    try:
        summary = ingest_all()
        tasks[task_id] = {"status": "done", "result": summary}
    except Exception as error:
        tasks[task_id] = {"status": "failed", "error": str(error)}


@app.post("/ingest")
def start_ingest(background_tasks: BackgroundTasks):
    task_id = str(uuid.uuid4())
    tasks[task_id] = {"status": "queued"}
    background_tasks.add_task(run_ingest, task_id)
    return {"task_id": task_id}


@app.get("/tasks/{task_id}")
def get_task(task_id: str):
    return tasks.get(task_id, {"status": "not found"})