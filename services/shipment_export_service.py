# services/shipment_export_service.py

from database.db import get_connection


def get_shipments_for_export(date_from=None, date_to=None, customer_id=None):
    conn = get_connection()
    cur = conn.cursor()

    query = """
        SELECT
            s.id AS shipment_id,
            c.name AS customer,
            si.qty,
            sb.brand,
            sb.batch,
            sb.expiry_date,
            si.price_with_vat,
            si.price_sum,
            si.cost_sum,
            s.warehouse_address,
            s.created_at
        FROM shipments s
        JOIN shipment_items si ON si.shipment_id = s.id
        JOIN stock_batches sb ON sb.id = si.stock_batch_id
        JOIN customers c ON c.id = s.customer_id
        WHERE 1=1
    """
    params = []

    if date_from:
        query += " AND s.created_at >= ?"
        params.append(date_from)

    if date_to:
        query += " AND s.created_at <= ?"
        params.append(date_to)

    if customer_id:
        query += " AND s.customer_id = ?"
        params.append(customer_id)

    query += " ORDER BY s.created_at DESC"

    cur.execute(query, params)
    rows = cur.fetchall()
    conn.close()
    return rows
