from fastapi import FastAPI
from fastapi.responses import JSONResponse, Response
from database import init_db, get_db_tasks, get_db_tasks_by_id, create_db_task, update_db_task, delete_db_task

app = FastAPI()

init_db()

@app.get("/")
def root():
    """
    Returns the root and endpoints
    """
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health")
def health_check():
    """
    Checks the health
    """
    return {"status" : "ok"}

@app.get("/tasks")
def fetch_all_tasks():
    """
    Fetches all the tasks
    """
    return {"tasks" : get_db_tasks()}

@app.get("/tasks/{task_id}")
def fetch_task_by_id(task_id: int):
    """
    Fetches the task by id
    """
    task = get_db_tasks_by_id(task_id)
    return task if task else JSONResponse(status_code= 404, content={"error" : f"Task {task_id} is not found"})

@app.post("/tasks")
def create_tasks(task: dict):
    """
    Create tasks
    """
    title = task.get("title")
    if not isinstance(title, str) or not title.strip():
        return JSONResponse(status_code= 400, content={"error" : "Bad Request"})
    return JSONResponse(status_code= 201, content= create_db_task(task))

@app.put("/tasks/{task_id}")
def update_tasks(task_id: int, new_task: dict):
    """
    Update tasks
    """
    title = new_task.get("title")
    done = new_task.get("done")
    if ("title" not in new_task and "done" not in new_task) \
            or ("title" in new_task and (not isinstance(title, str) or not title.strip())) \
            or ("done" in new_task and not isinstance(done, bool)):
        return JSONResponse(status_code=400, content={"error": "Bad Request"})
    
    row = update_db_task(task_id, new_task)
    return JSONResponse(status_code= 200, content=row) if row else JSONResponse(status_code= 404, content={"error" : f"Task {task_id} is not found"})

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """
    Delete tasks
    """
    if delete_db_task(task_id) is None:
        return JSONResponse(status_code= 404, content={"error" : f"Task {task_id} is not found"})
    return Response(status_code= 204)
