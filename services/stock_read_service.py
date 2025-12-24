from database.db import get_connection

def get_available_qty(brand, batch):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT COALESCE(SUM(quantity),0) AS total
        FROM stock_batches
        WHERE brand=? AND batch=? AND expiry_date>=DATE('now')
    """, (brand, batch))
    row = cur.fetchone()
    conn.close()
    return row["total"]
