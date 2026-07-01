import psycopg

DB_NAME = "task_db"
DB_USER = "ym"

def get_connection():
    return psycopg.connect(
            dbname=DB_NAME,
            user=DB_USER,
    )

