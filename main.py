import sys
from db import get_connection

def list_tasks():
    sql = """
    SELECT
        id,
        title,
        status,
        created_at
    FROM tasks
    ORDER BY id;
    """

    with get_connection()as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            rows = cur.fetchall()
    for row in rows:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")

def add_task(title: str, description: str = ""):
    sql = """
    INSERT INTO tasks (title, description)
    VALUES (%s, %s)
    RETURING id;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (title, description))
            task_id = cur.fetchone()[0]

    print(f"追加しました: id={task_id}")

def done_task(task_id: int):
    sql = """
    UPDATE tasks
    SET status = 'done'
    WHERE id = %s;
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (task_id,))
    print(f"完了にしました: id={task_id}")

def main():
    if len(sys.argv) < 2:
        print("使い方:")
        print("  python main.py list  ")
        print("  python main.py add タイトル 説明  ")
        print("  python main.py done ID  ")
        return

    command = sys.argv[1]

    if command == "list":
        list_tasks()

    elif command == "add":
        if len(sys.argv) < 3:
            print("タイトルが必要です")
            return

        title = sys.argv[2]
        description = sys.argv[3] if len(sys.argv) >= 4 else ""
        add_task(title, description)

    elif command == "done":
        if len(sys.argv) < 3:
            print("IDが必要です")
            return

        task_id = int(sys.argv[2])
        done_task(task_id)

    else:
        print(f"不明なコマンド:{command}")

if __name__ == "__main__":
    main()

