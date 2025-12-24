# ui/stock.py
# =====================================================
# STOCK VIEW — БАЗА ОСТАТКОВ / ПРИХОД
# =====================================================

import tkinter as tk
from tkinter import ttk

from ui.style import *
from database.db import get_connection


# =====================================================
# MAIN VIEW
# =====================================================

def stock_view(parent):
    frame = tk.Frame(parent, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    # ---------- TITLE ----------
    tk.Label(
        frame,
        text="База остатков",
        font=FONT_H1,
        fg=WHITE,
        bg=BG
    ).pack(anchor="w", pady=(0, 10))

    # =================================================
    # TOOLBAR
    # =================================================
    toolbar = tk.Frame(frame, bg=BG)
    toolbar.pack(fill="x", pady=5)

    tk.Button(
        toolbar,
        text="➕ Внести приход",
        bg=PRIMARY,
        fg=WHITE,
        command=lambda: _info("Окно прихода будет подключено")
    ).pack(side="left")

    tk.Button(
        toolbar,
        text="📤 Экспорт",
        bg=INFO,
        fg=WHITE,
        command=lambda: _info("Экспорт будет подключен")
    ).pack(side="left", padx=5)

    # =================================================
    # TABLE
    # =================================================
    columns = (
        "brand",
        "batch",
        "expiry_date",
        "quantity",
        "cost",
        "price_with_vat"
    )

    tree = ttk.Treeview(
        frame,
        columns=columns,
        show="headings",
        height=16
    )

    headings = {
        "brand": "Бренд",
        "batch": "Серия",
        "expiry_date": "Срок годности",
        "quantity": "Остаток",
        "cost": "Себестоимость",
        "price_with_vat": "Цена с НДС"
    }

    for col in columns:
        tree.heading(col, text=headings[col])
        tree.column(col, width=140, anchor="center")

    tree.pack(fill="both", expand=True, pady=10)

    _load_stock(tree)


# =====================================================
# DATA
# =====================================================

def _load_stock(tree):
    tree.delete(*tree.get_children())

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            brand,
            batch,
            expiry_date,
            quantity,
            cost,
            price_with_vat
        FROM stock_batches
        ORDER BY expiry_date ASC
    """)

    rows = cur.fetchall()
    conn.close()

    for r in rows:
        tree.insert(
            "",
            "end",
            values=(
                r["brand"],
                r["batch"],
                r["expiry_date"],
                r["quantity"],
                r["cost"],
                r["price_with_vat"]
            )
        )


# =====================================================
# HELPERS
# =====================================================

def _info(text):
    import tkinter.messagebox as mb
    mb.showinfo("Информация", text)
