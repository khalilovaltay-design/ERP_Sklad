# ui/history.py

import tkinter as tk
from tkinter import ttk
from ui.style import *
from services.history_service import list_history


def history_view(parent):
    frame = tk.Frame(parent, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    tk.Label(
        frame,
        text="История событий",
        font=FONT_TITLE,
        fg=WHITE,
        bg=BG
    ).pack(anchor="w", pady=(0, 15))

    table = ttk.Treeview(
        frame,
        columns=("entity", "action", "date"),
        show="headings"
    )
    table.pack(fill="both", expand=True)

    table.heading("entity", text="Объект")
    table.heading("action", text="Действие")
    table.heading("date", text="Дата")

def list_history(entity_type=None, date_from=None, date_to=None):
    conn = get_connection()
    cur = conn.cursor()

    query = "SELECT * FROM events_history WHERE 1=1"
    params = []

    if entity_type:
        query += " AND entity_type=?"
        params.append(entity_type)

    if date_from:
        query += " AND created_at >= ?"
        params.append(date_from)

    if date_to:
        query += " AND created_at <= ?"
        params.append(date_to)

    query += " ORDER BY created_at DESC"

    cur.execute(query, params)
    rows = cur.fetchall()
    conn.close()
    return rows

def load_history(table):
    table.delete(*table.get_children())

    for h in list_history():
        table.insert(
            "",
            "end",
            values=(h["entity_type"], h["action"], h["created_at"])
        )
