# ui/customers.py
# =====================================================
# CUSTOMERS VIEW
# =====================================================

import tkinter as tk
from tkinter import ttk, messagebox

from ui.style import *
from services.history_service import log_event
from database.db import get_connection


# =====================================================
# MAIN VIEW
# =====================================================

def customers_view(parent):
    frame = tk.Frame(parent, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    # ---------- TITLE ----------
    tk.Label(
        frame,
        text="Покупатели",
        font=FONT_H1,
        fg=WHITE,
        bg=BG
    ).pack(anchor="w", pady=(0, 10))

    # =================================================
    # TOOLBAR (❗ ВАЖНО — РАНЬШЕ ЕЁ НЕ БЫЛО)
    # =================================================
    toolbar = tk.Frame(frame, bg=BG)
    toolbar.pack(fill="x", pady=5)

    tk.Button(
        toolbar,
        text="➕ Добавить",
        bg=PRIMARY,
        fg=WHITE,
        command=lambda: _add_customer(tree)
    ).pack(side="left")

    tk.Button(
        toolbar,
        text="🗑 Удалить",
        bg=DANGER,
        fg=WHITE,
        command=lambda: _delete_customer(tree)
    ).pack(side="left", padx=5)

    # =================================================
    # TABLE
    # =================================================
    columns = ("id", "inn_bin", "name", "phone", "manager", "status")

    tree = ttk.Treeview(
        frame,
        columns=columns,
        show="headings",
        height=15
    )

    headings = {
        "id": "ID",
        "inn_bin": "ИНН / БИН",
        "name": "Название",
        "phone": "Телефон",
        "manager": "Менеджер",
        "status": "Статус"
    }

    for col in columns:
        tree.heading(col, text=headings[col])
        tree.column(col, width=140, anchor="center")

    tree.pack(fill="both", expand=True, pady=10)

    _load_customers(tree)


# =====================================================
# DATA
# =====================================================

def _load_customers(tree):
    tree.delete(*tree.get_children())

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, inn_bin, name, phone, manager, status
        FROM customers
        ORDER BY created_at DESC
    """)
    rows = cur.fetchall()
    conn.close()

    for r in rows:
        tree.insert(
            "",
            "end",
            values=(
                r["id"],
                r["inn_bin"],
                r["name"],
                r["phone"],
                r["manager"],
                r["status"]
            )
        )


# =====================================================
# ACTIONS
# =====================================================

def _add_customer(tree):
    messagebox.showinfo(
        "Информация",
        "Форма добавления покупателя\n(будет подключена следующим шагом)"
    )


def _delete_customer(tree):
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Внимание", "Выберите покупателя")
        return

    item = tree.item(selected[0])
    customer_id = item["values"][0]

    if not messagebox.askyesno(
        "Подтверждение",
        "Удалить выбранного покупателя?"
    ):
        return

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM customers WHERE id=?", (customer_id,))
    conn.commit()
    conn.close()

    log_event("customer", customer_id, "delete")
    _load_customers(tree)
