# services/sellers_service.py

from database.db import get_connection
from services.history_service import log_event


def create_seller(data: dict):
    if not data.get("inn_bin") or not data.get("name"):
        raise ValueError("ИНН/БИН и Название обязательны")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO sellers
        (inn_bin, name, country, email, phone, manager,
         office_address, warehouse_address, comment)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["inn_bin"],
        data["name"],
        data.get("country"),
        data.get("email"),
        data.get("phone"),
        data.get("manager"),
        data.get("office_address"),
        data.get("warehouse_address"),
        data.get("comment")
    ))

    seller_id = cur.lastrowid
    conn.commit()
    conn.close()

    log_event("seller", seller_id, "create", str(data))
    return seller_id


def list_sellers(active_only=True):
    conn = get_connection()
    cur = conn.cursor()

    if active_only:
        cur.execute("SELECT * FROM sellers WHERE status='active' ORDER BY created_at DESC")
    else:
        cur.execute("SELECT * FROM sellers ORDER BY created_at DESC")

    rows = cur.fetchall()
    conn.close()
    return rows


def update_seller(seller_id, data: dict):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE sellers SET
            name=?,
            country=?,
            email=?,
            phone=?,
            manager=?,
            office_address=?,
            warehouse_address=?,
            comment=?,
            updated_at=CURRENT_TIMESTAMP
        WHERE id=?
    """, (
        data["name"],
        data.get("country"),
        data.get("email"),
        data.get("phone"),
        data.get("manager"),
        data.get("office_address"),
        data.get("warehouse_address"),
        data.get("comment"),
        seller_id
    ))

    conn.commit()
    conn.close()

    log_event("seller", seller_id, "update", str(data))


def archive_seller(seller_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE sellers
        SET status='archived', updated_at=CURRENT_TIMESTAMP
        WHERE id=?
    """, (seller_id,))

    conn.commit()
    conn.close()

    log_event("seller", seller_id, "archive")
