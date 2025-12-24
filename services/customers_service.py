from database.db import get_connection
from services.history_service import log_event


def create_customer(data: dict):
    if not data.get("inn_bin") or not data.get("name"):
        raise ValueError("ИНН и название обязательны")

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            INSERT INTO customers
            (inn_bin, name, email, phone, manager, office_address, delivery_address, comment)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["inn_bin"],
            data["name"],
            data.get("email"),
            data.get("phone"),
            data.get("manager"),
            data.get("office_address"),
            data.get("delivery_address"),
            data.get("comment")
        ))

        customer_id = cur.lastrowid
        conn.commit()

        log_event(
            entity_type="customer",
            entity_id=customer_id,
            action="create",
            payload=str(data)
        )

        return customer_id

    finally:
        conn.close()


# services/customers_service.py

from database.db import get_connection
from services.history_service import log_event


def list_customers(active_only=True):
    conn = get_connection()
    cur = conn.cursor()

    if active_only:
        cur.execute("SELECT * FROM customers WHERE status='active' ORDER BY created_at DESC")
    else:
        cur.execute("SELECT * FROM customers ORDER BY created_at DESC")

    rows = cur.fetchall()
    conn.close()
    return rows


def update_customer(customer_id, data: dict):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE customers SET
            name=?,
            email=?,
            phone=?,
            manager=?,
            office_address=?,
            delivery_address=?,
            comment=?,
            updated_at=CURRENT_TIMESTAMP
        WHERE id=?
    """, (
        data["name"],
        data.get("email"),
        data.get("phone"),
        data.get("manager"),
        data.get("office_address"),
        data.get("delivery_address"),
        data.get("comment"),
        customer_id
    ))

    conn.commit()
    conn.close()

    log_event("customer", customer_id, "update", str(data))


def archive_customer(customer_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE customers
        SET status='archived', updated_at=CURRENT_TIMESTAMP
        WHERE id=?
    """, (customer_id,))

    conn.commit()
    conn.close()

    log_event("customer", customer_id, "archive")
