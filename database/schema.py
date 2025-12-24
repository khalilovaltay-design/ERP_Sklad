# database/schema.py
# =====================================================
# DATABASE SCHEMA (SINGLE SOURCE OF TRUTH)
# =====================================================

from database.db import get_connection


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    # =================================================
    # CUSTOMERS
    # =================================================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        inn_bin TEXT UNIQUE NOT NULL,
        name TEXT NOT NULL,
        email TEXT,
        phone TEXT,
        manager TEXT,
        office_address TEXT,
        delivery_address TEXT,
        comment TEXT,
        status TEXT DEFAULT 'active',
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # =================================================
    # SELLERS
    # =================================================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS sellers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        inn_bin TEXT UNIQUE NOT NULL,
        name TEXT NOT NULL,
        country TEXT,
        email TEXT,
        phone TEXT,
        manager TEXT,
        office_address TEXT,
        warehouse_address TEXT,
        comment TEXT,
        status TEXT DEFAULT 'active',
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # =================================================
    # STOCK BATCHES (ПРИХОД / ОСТАТКИ)
    # =================================================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS stock_batches (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        document TEXT,
        brand TEXT NOT NULL,
        seller_id INTEGER,
        batch TEXT NOT NULL,
        expiry_date DATE NOT NULL,
        box_qty INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        cost REAL NOT NULL,
        price_with_vat REAL NOT NULL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (seller_id) REFERENCES sellers(id)
    )
    """)

    # =================================================
    # CUSTOMER PRICES (АКТУАЛЬНАЯ ЦЕНА)
    # =================================================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS customer_prices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER NOT NULL,
        brand TEXT NOT NULL,
        batch TEXT NOT NULL,
        expiry_date DATE NOT NULL,
        price_with_vat REAL NOT NULL,
        price_date DATE NOT NULL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (customer_id) REFERENCES customers(id)
    )
    """)

    # =================================================
    # CUSTOMER PRICES HISTORY (АУДИТ ЦЕН)
    # =================================================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS customer_prices_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_price_id INTEGER NOT NULL,
        old_price REAL,
        new_price REAL NOT NULL,
        changed_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        changed_by TEXT DEFAULT 'system',
        FOREIGN KEY (customer_price_id) REFERENCES customer_prices(id)
    )
    """)

    # =================================================
    # SHIPMENTS (ШАПКА ОТГРУЗКИ)
    # =================================================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS shipments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER NOT NULL,
        warehouse_address TEXT NOT NULL,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (customer_id) REFERENCES customers(id)
    )
    """)

    # =================================================
    # SHIPMENT ITEMS (СТРОКИ ОТГРУЗКИ)
    # =================================================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS shipment_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        shipment_id INTEGER NOT NULL,
        stock_batch_id INTEGER NOT NULL,
        qty INTEGER NOT NULL,
        price_with_vat REAL NOT NULL,
        cost_sum REAL NOT NULL,
        price_sum REAL NOT NULL,
        FOREIGN KEY (shipment_id) REFERENCES shipments(id),
        FOREIGN KEY (stock_batch_id) REFERENCES stock_batches(id)
    )
    """)

    # =================================================
    # EVENTS HISTORY (ЕДИНЫЙ АУДИТ)
    # =================================================
    cur.execute("""
    CREATE TABLE IF NOT EXISTS events_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        entity_type TEXT NOT NULL,
        entity_id INTEGER NOT NULL,
        action TEXT NOT NULL,
        payload TEXT,
        actor TEXT DEFAULT 'system',
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()
