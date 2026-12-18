from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

tasks: list[dict] = [
    {"id": 1, "title": "clean house", "done": False},
    {"id": 2, "title": "wash dishes", "done": True},
    {"id": 3, "title": "code overnight", "done": True}
    ]


@app.get("/")
def root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health")
def health_check():
    return {"status" : "ok"}

@app.get("/tasks")
def fetch_all_tasks():
    return {"tasks" : tasks}

@app.get("/tasks/{task_id}")
def fetch_task_by_id(task_id: int):
    try:
        match = [task for task in tasks if task["id"] == task_id]
        return match[0]
    except IndexError:
        return JSONResponse(status_code= 404, content={"error" : f"Task {task_id} is not found"})

