# ui/sellers.py
# =====================================================
# SELLERS VIEW
# =====================================================

import tkinter as tk
from tkinter import ttk, messagebox

from ui.style import *
from services.history_service import log_event
from database.db import get_connection


# =====================================================
# MAIN VIEW
# =====================================================

def sellers_view(parent):
    frame = tk.Frame(parent, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    # ---------- TITLE ----------
    tk.Label(
        frame,
        text="Продавцы",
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
        text="➕ Добавить",
        bg=PRIMARY,
        fg=WHITE,
        command=lambda: _add_seller(tree)
    ).pack(side="left")

    tk.Button(
        toolbar,
        text="🗑 Удалить",
        bg=DANGER,
        fg=WHITE,
        command=lambda: _delete_seller(tree)
    ).pack(side="left", padx=5)

    # =================================================
    # TABLE
    # =================================================
    columns = ("id", "inn_bin", "name", "country", "manager", "status")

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
        "country": "Страна",
        "manager": "Менеджер",
        "status": "Статус"
    }

    for col in columns:
        tree.heading(col, text=headings[col])
        tree.column(col, width=140, anchor="center")

    tree.pack(fill="both", expand=True, pady=10)

    _load_sellers(tree)


# =====================================================
# DATA
# =====================================================

def _load_sellers(tree):
    tree.delete(*tree.get_children())

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, inn_bin, name, country, manager, status
        FROM sellers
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
                r["country"],
                r["manager"],
                r["status"]
            )
        )


# =====================================================
# ACTIONS
# =====================================================

def _add_seller(tree):
    messagebox.showinfo(
        "Информация",
        "Форма добавления продавца\n(будет подключена следующим шагом)"
    )


def _delete_seller(tree):
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Внимание", "Выберите продавца")
        return

    item = tree.item(selected[0])
    seller_id = item["values"][0]

    if not messagebox.askyesno(
        "Подтверждение",
        "Удалить выбранного продавца?"
    ):
        return

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM sellers WHERE id=?", (seller_id,))
    conn.commit()
    conn.close()

    log_event("seller", seller_id, "delete")
    _load_sellers(tree)
