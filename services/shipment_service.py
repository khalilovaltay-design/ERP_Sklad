# services/shipment_service.py

from database.db import get_connection
from services.history_service import log_event


def create_shipment(customer_id, warehouse_address, items: list):
    """
    items = [
      {
        "brand": str,
        "batch": str,
        "expiry_date": "YYYY-MM-DD",
        "unit_qty": int,          # ед. в упаковке
        "packages": int,          # количество упаковок
        "price_with_vat": float
      }
    ]
    """

    conn = get_connection()
    cur = conn.cursor()

    try:
        # 1️⃣ создаём шапку отгрузки
        cur.execute("""
            INSERT INTO shipments (customer_id, warehouse_address)
            VALUES (?, ?)
        """, (customer_id, warehouse_address))
        shipment_id = cur.lastrowid

        # 2️⃣ обрабатываем строки
        for item in items:
            required_qty = item["unit_qty"] * item["packages"]

            # получаем партии FIFO
            cur.execute("""
                SELECT id, quantity, cost
                FROM stock_batches
                WHERE brand=? AND batch=? AND expiry_date>=DATE('now')
                  AND quantity > 0
                ORDER BY expiry_date, created_at
            """, (item["brand"], item["batch"]))

            batches = cur.fetchall()
            remaining = required_qty

            for b in batches:
                if remaining <= 0:
                    break

                batch_id = b["id"]
                available = b["quantity"]
                take_qty = min(available, remaining)

                cost_sum = take_qty * b["cost"]
                price_sum = take_qty * item["price_with_vat"]

                # списываем склад
                cur.execute("""
                    UPDATE stock_batches
                    SET quantity = quantity - ?
                    WHERE id=?
                """, (take_qty, batch_id))

                # записываем строку отгрузки
                cur.execute("""
                    INSERT INTO shipment_items
                    (shipment_id, stock_batch_id, qty, price_with_vat, cost_sum, price_sum)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    shipment_id,
                    batch_id,
                    take_qty,
                    item["price_with_vat"],
                    cost_sum,
                    price_sum
                ))

                remaining -= take_qty

            # ❗ частичная отгрузка допустима — остаток просто не отгружается

        conn.commit()

        log_event("shipment", shipment_id, "create", f"Customer {customer_id}")

        return shipment_id

    except Exception as e:
        conn.rollback()
        raise e

    finally:
        conn.close()
