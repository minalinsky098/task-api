from fastapi import FastAPI
from fastapi.responses import JSONResponse, Response
from database import init_db

app = FastAPI()

tasks: list[dict] = [
    {"id": 1, "title": "clean house", "done": False},
    {"id": 2, "title": "wash dishes", "done": True},
    {"id": 3, "title": "code overnight", "done": True}
    ]

curr_id = 3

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
    return {"tasks" : tasks}

@app.get("/tasks/{task_id}")
def fetch_task_by_id(task_id: int):
    """
    Fetches the task by id
    """
    try:
        match = [task for task in tasks if task["id"] == task_id]
        return match[0]
    except IndexError:
        return JSONResponse(status_code= 404, content={"error" : f"Task {task_id} is not found"})
    
@app.post("/tasks")
def create_tasks(task: dict):
    """
    Create tasks
    """
    title = task.get("title")
    if not isinstance(title, str) or not title.strip():
        return JSONResponse(status_code= 400, content={"error" : "Bad Request"})
    global curr_id 
    curr_id += 1
    new_task = {"id": curr_id, "title": title , "done": False}
    tasks.append(new_task)
    return JSONResponse(status_code= 201, content= new_task)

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
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = new_task.get("title", task["title"])
            task["done"] = new_task.get("done", task["done"])
            return JSONResponse(status_code= 200, content=task)
    
    return JSONResponse(status_code= 404, content={"error" : f"Task {task_id} is not found"})

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """
    Delete tasks
    """
    task = fetch_task_by_id(task_id)
    if isinstance(task, JSONResponse):
        return task
    
    tasks.remove(task)
    return Response(status_code= 204)
