import sqlite3
from datetime import datetime

DB_NAME = 'todo.db'

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                done INTEGER NOT NULL DEFAULT 0,
                title TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

def add_task(title):
    with get_connection() as conn:
        conn.execute(
            'INSERT INTO tasks (title, created_at) VALUES (?, ?)',
            (title, datetime.now().strftime('%Y-%m-%d %H:%M'))
            )


def get_task():
    with get_connection() as conn:
        return conn.execute('SELECT * FROM tasks ORDER BY done, id').fetchall()

def toggle_task(task_id):
    with get_connection() as conn:
        cur = conn.execute(
             'UPDATE tasks SET done = 1 - done  WHERE id = ?', (task_id,)
        )
        return cur.rowcount > 0
     
def delete_task(task_id):
    with get_connection() as conn:
        cur = conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        return cur.rowcount > 0

def show_tasks():
    tasks = get_task()
    if not tasks:
        print('the list is empty')
        return
    print('your missions')
    for t in tasks:
        mark = '[x]' if t['done'] else '[ ]'
        print(f"{t['id']:>3}. {mark} {t['title']} ({t['created_at']})")

def aks_id(prompt):
    value = input(prompt).strip()
    if not value.isdigit():
        print('have to type in the number')
        return
    return int(value)

def main():
    init_db()
    while True:
        print('1 - showtasks')
        print('2 - add tasks')
        print('3 - toggle tasks')
        print('4 - delete tasks')
        print('0 - exit')

        choice = input('choice: ').strip()
        if choice == '1':
            show_tasks()
        elif choice == '2':
            title = input('title: ').strip()
            if title:
                add_task(title)
                print('added')
            else:
                print('title is empty!!!!')
        elif choice == '3':
            show_tasks()
            task_id = aks_id('id to to')
            if task_id is not None:
                if toggle_task(task_id):
                    print('toggled')
                else:
                    print('not found')
        elif choice == "4":
            show_tasks()
            task_id = aks_id('id to delete: ')
            if task_id is not None:
                if delete_task(task_id):
                    print('delete')
                else:
                    print('not found')
        elif choice == '0':
            print('bye bye')
            break
        else:
            print('i dont now!!')

main()
