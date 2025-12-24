from database.db import get_connection

def log_event(entity_type, entity_id, action, payload="", actor="system"):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO events_history
        (entity_type, entity_id, action, payload, actor)
        VALUES (?, ?, ?, ?, ?)
    """, (entity_type, entity_id, action, payload, actor))
    conn.commit()
    conn.close()

def list_history(entity_type=None):
    conn = get_connection()
    cur = conn.cursor()
    if entity_type:
        cur.execute(
            "SELECT * FROM events_history WHERE entity_type=? ORDER BY created_at DESC",
            (entity_type,)
        )
    else:
        cur.execute("SELECT * FROM events_history ORDER BY created_at DESC")
    rows = cur.fetchall()
    conn.close()
    return rows
