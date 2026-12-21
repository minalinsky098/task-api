import os

import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()

def get_db_connection():
    return psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row)

def init_db():
    conn = get_db_connection()
    conn.execute("""
                 CREATE TABLE IF NOT EXISTS tasks(
                    id SERIAL PRIMARY KEY, 
                    title TEXT NOT NULL,
                    done BOOLEAN NOT NULL DEFAULT False 
                 )
                 """)
    count = conn.execute("SELECT COUNT(*) AS count FROM tasks").fetchone()["count"]
    if count == 0:
        conn.cursor().executemany(
            "INSERT INTO tasks (title, done) VALUES (%s, %s)",
            [("clean house", False), ("wash dishes", True), ("code overnight", True)],
        )
    conn.commit()
    conn.close()
    
def delete_db_task(task_id: int):
    conn = get_db_connection()
    row = conn.execute("DELETE FROM tasks WHERE id = %s RETURNING *", (task_id,)).fetchone()
    conn.commit()
    conn.close()
    return return_tasks([row])[0] if row else None
     
def update_db_task(task_id: int, task: dict):
    conn = get_db_connection()
    row = conn.execute("""
                       UPDATE tasks
                       SET title = COALESCE(%s, title), done = COALESCE(%s, done)
                       WHERE id = %s
                       RETURNING *
                       """, (task.get("title"), task.get("done"), task_id)).fetchone()
    conn.commit()
    conn.close()
    return return_tasks([row])[0] if row else None

def create_db_task(task:dict):
    conn = get_db_connection()
    row = conn.execute("""
                       INSERT INTO tasks(title)
                       VALUES (%s)
                       RETURNING *
                       """, (task["title"],)).fetchone()
    conn.commit()
    conn.close()
    return return_tasks([row])[0]
    
def get_db_tasks():
    conn = get_db_connection()
    rows = convert_rows(conn.execute("""
                       SELECT * FROM tasks
                       """).fetchall())
    conn.close()
    return return_tasks(rows)

def get_db_tasks_by_id(task_id: int):
    conn = get_db_connection()
    row = conn.execute("""
                       SELECT * FROM tasks
                       WHERE id = (%s)
                       """, (task_id,)).fetchone()
    conn.close()
    return return_tasks([row])[0] if row else None

def return_tasks(rows: list):
    return [{**dict(row), "done": bool(row["done"])} for row in rows]

def convert_rows(records):
    rows = [dict(record) for record in records]
    return rows

    