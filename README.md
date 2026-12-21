# Task API

A small to-do list API built with FastAPI for the FlyRank Backend AI Engineering track (BE-01, BE-02 and BE-04). It supports full CRUD on tasks, which are stored in Postgres. The app and the database run together in Docker, and the data survives restarting both.

## Running with Docker

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/) running.

1. Copy `.env.example` to `.env` and set your own password.
2. Run `docker compose up -d --build`.
3. Open <http://127.0.0.1:8000/docs>.

This starts two containers: `db` runs Postgres 17 and keeps its data in the `pgdata` volume, and `app` runs the API, built from the `Dockerfile`.

To run the app outside Docker instead, for example with auto-reload while coding, start only the database with `docker compose up -d db`, then run `uv run fastapi dev main.py`. The app then connects with the `DATABASE_URL` in `.env`.

## Moving from SQLite to Postgres

Only `database.py` changed. Its functions kept the same names, arguments and return values, so `main.py` (the routes and validation) is unchanged. There is no separate repository class: the functions in `database.py` are the interface the routes call.

The changes inside `database.py`:

- It connects with psycopg, using `DATABASE_URL` from `.env`.
- `id` is `SERIAL` instead of `INTEGER AUTOINCREMENT`.
- Query placeholders are `%s` instead of `?`.

## Persistence check

1. Created a task called "restart check" with `POST /tasks`.
2. Ran `docker compose down`, which removed both containers but kept the volume.
3. Ran `docker compose up -d`, which created new containers.
4. `GET /tasks` still returned "restart check" with id 4.

## Earlier version: SQLite

For BE-02, tasks were stored in SQLite. I chose it because it needs no separate server or installation: the whole database is one file, and Python supports it out of the box.

The file was `tasks.db`, in the project folder. The app created it on the first start, along with the `tasks` table, and added three example tasks if the table was empty. The Postgres version does the same seeding.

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
