from app.db.database import get_connection

def init_learning_records_table():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS learning_records(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                input_text TEXT NOT NULL,
                progress TEXT NOT NULL,
                skills TEXT NOT NULL,
                gaps TEXT NOT NULL,
                next_tasks TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

def create_learning_record(
        input_text: str,
        progress: str,
        skills: str,
        gaps: str,
        next_tasks: str,
):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO learning_records (
                input_text,
                progress,
                skills,
                gaps,
                next_tasks,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, datetime('now', 'localtime'))
            """,
            (
                input_text,
                progress,
                skills,
                gaps,
                next_tasks,
            ),
        )

        return cursor.lastrowid
    
def get_learning_records(limit: int =10):
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT
                id,
                input_text,
                progress,
                skills,
                gaps,
                next_tasks,
                created_at
            FROM learning_records
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()

        return rows
    
def delete_learning_record(record_id: int) -> bool:
    with get_connection() as connection:
        cursor = connection.execute(
            """
            DELETE FROM learning_records
            WHERE id = ?
            """,
            (record_id,)
        )
        return cursor.rowcount > 0
