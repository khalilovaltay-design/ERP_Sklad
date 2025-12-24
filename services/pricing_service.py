from database.db import get_connection

def get_customer_price(customer_id, brand, batch, expiry_date):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT price_with_vat
        FROM customer_prices
        WHERE customer_id=? AND brand=? AND batch=? AND expiry_date=?
        ORDER BY price_date DESC LIMIT 1
    """, (customer_id, brand, batch, expiry_date))
    row = cur.fetchone()
    conn.close()
    if not row:
        raise ValueError("Цена для покупателя не найдена")
    return row["price_with_vat"]
