# ui/prices.py
# =====================================================
# PRICES VIEW — ЦЕНЫ ДЛЯ ПОКУПАТЕЛЯ / ИСТОРИЯ ЦЕН
# =====================================================

import tkinter as tk
from tkinter import ttk, messagebox

from ui.style import *
from database.db import get_connection
from services.history_service import log_event


# =====================================================
# MAIN VIEW
# =====================================================

def prices_view(parent):
    frame = tk.Frame(parent, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    # ---------- TITLE ----------
    tk.Label(
        frame,
        text="Цены для покупателей",
        font=FONT_H1,
        fg=WHITE,
        bg=BG
    ).pack(anchor="w", pady=(0, 10))

    # =================================================
    # FILTER BAR
    # =================================================
    filters = tk.Frame(frame, bg=BG)
    filters.pack(fill="x", pady=5)

    tk.Label(filters, text="Покупатель:", fg=TEXT, bg=BG).pack(side="left")
    customer_cb = ttk.Combobox(filters, width=40)
    customer_cb.pack(side="left", padx=5)

    _load_customers(customer_cb)

    # =================================================
    # TOOLBAR
    # =================================================
    toolbar = tk.Frame(frame, bg=BG)
    toolbar.pack(fill="x", pady=5)

    tk.Button(
        toolbar,
        text="➕ Добавить цену",
        bg=PRIMARY,
        fg=WHITE,
        command=lambda: _add_price(customer_cb, tree)
    ).pack(side="left")

    tk.Button(
        toolbar,
        text="📜 История цен",
        bg=INFO,
        fg=WHITE,
        command=lambda: _show_history(customer_cb)
    ).pack(side="left", padx=5)

    # =================================================
    # TABLE
    # =================================================
    columns = (
        "brand",
        "batch",
        "expiry_date",
        "price_with_vat",
        "price_date"
    )

    tree = ttk.Treeview(
        frame,
        columns=columns,
        show="headings",
        height=15
    )

    headings = {
        "brand": "Бренд",
        "batch": "Серия",
        "expiry_date": "Срок",
        "price_with_vat": "Цена с НДС",
        "price_date": "Дата начала"
    }

    for col in columns:
        tree.heading(col, text=headings[col])
        tree.column(col, width=160, anchor="center")

    tree.pack(fill="both", expand=True, pady=10)

    _load_prices(customer_cb, tree)


# =====================================================
# LOADERS
# =====================================================

def _load_customers(cb):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM customers ORDER BY name")
    rows = cur.fetchall()
    conn.close()

    cb["values"] = [r["name"] for r in rows]
    cb._map = {r["name"]: r["id"] for r in rows}


def _load_prices(customer_cb, tree):
    tree.delete(*tree.get_children())

    name = customer_cb.get()
    if not name:
        return

    customer_id = customer_cb._map.get(name)
    if not customer_id:
        return

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT brand, batch, expiry_date, price_with_vat, price_date
        FROM customer_prices
        WHERE customer_id=?
        ORDER BY price_date DESC
    """, (customer_id,))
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
                r["price_with_vat"],
                r["price_date"]
            )
        )


# =====================================================
# ACTIONS
# =====================================================

def _add_price(customer_cb, tree):
    if not customer_cb.get():
        messagebox.showwarning("Внимание", "Выберите покупателя")
        return

    messagebox.showinfo(
        "Информация",
        "Окно добавления цены\n(будет подключено следующим шагом)"
    )


def _show_history(customer_cb):
    if not customer_cb.get():
        messagebox.showwarning("Внимание", "Выберите покупателя")
        return

    messagebox.showinfo(
        "История цен",
        "Окно истории цен\n(будет подключено следующим шагом)"
    )
