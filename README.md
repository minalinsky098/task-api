# Task API

A small to-do list API built with FastAPI for the FlyRank Backend AI Engineering track (BE-01 and BE-02). It supports full CRUD on tasks, which are stored in SQLite, so they survive a server restart.

## Run it

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) installed. From the project folder:

```sh
uv run fastapi dev main.py
```

`uv run` creates the virtual environment and installs the pinned dependencies from `uv.lock` the first time, then starts the server at <http://localhost:8000>. Interactive docs are at <http://localhost:8000/docs>.

## Database

Tasks are stored in SQLite. I chose it because it needs no separate server or installation: the whole database is one file, and Python supports it out of the box.

The file is `tasks.db`, in the project folder. The app creates it on the first start, along with the `tasks` table, and adds three example tasks if the table is empty. It's in `.gitignore`, so every clone starts with its own database.

All the SQL is in `database.py`. For example, this query lists the completed tasks:

```sql
SELECT * FROM tasks WHERE done = 1;
```

Here are the queries I ran in DB Browser for SQLite:

![Five SQL queries and their results in DB Browser for SQLite](docs/database.png)

## Endpoints

| Method | Path | Body | Success | Errors |
| --- | --- | --- | --- | --- |
| GET | `/` | | 200, API name, version and endpoints | |
| GET | `/health` | | 200, `{"status": "ok"}` | |
| GET | `/tasks` | | 200, all tasks | |
| GET | `/tasks/{task_id}` | | 200, one task | 404 if the id doesn't exist |
| POST | `/tasks` | `{"title": "Buy milk"}` | 201, the new task | 400 if `title` is missing, empty or not text |
| PUT | `/tasks/{task_id}` | `title` and/or `done` | 200, the updated task | 400 for an empty or invalid body, 404 if the id doesn't exist |
| DELETE | `/tasks/{task_id}` | | 204, no body | 404 if the id doesn't exist |

A task looks like `{"id": 1, "title": "clean house", "done": false}`. Errors come back as JSON with an `error` key, for example `{"error": "Task 99 is not found"}`.

## Example

Creating a task:

```sh
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Buy milk"}'
```

```text
HTTP/1.1 201 Created
date: Fri, 18 Dec 2026 11:07:20 GMT
server: uvicorn
content-length: 40
content-type: application/json

{"id":4,"title":"Buy milk","done":false}
```

## Swagger UI

![Swagger UI listing all seven endpoints](docs/swagger.png)
