# ui/shipments.py
# =====================================================
# SHIPMENTS VIEW — ИСТОРИЯ ОТГРУЗОК + ЗАЯВКА
# =====================================================

import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from ui.style import *
from database.db import get_connection
from services.history_service import list_history


# =====================================================
# MAIN VIEW
# =====================================================

def shipments_view(parent):
    frame = tk.Frame(parent, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    # ---------- TITLE ----------
    tk.Label(
        frame,
        text="История отгрузок",
        font=FONT_H1,
        fg=WHITE,
        bg=BG
    ).pack(anchor="w", pady=(0, 10))

    # =================================================
    # TOP BAR (❗ РАНЬШЕ ЕЁ НЕ БЫЛО)
    # =================================================
    top = tk.Frame(frame, bg=BG)
    top.pack(fill="x", pady=5)

    tk.Button(
        top,
        text="🟢 Добавить заявку",
        bg=PRIMARY,
        fg=WHITE,
        command=_add_order
    ).pack(side="left")

    tk.Button(
        top,
        text="📤 Экспорт XLSX",
        bg=INFO,
        fg=WHITE,
        command=_export_xlsx
    ).pack(side="left", padx=5)

    tk.Button(
        top,
        text="📄 Экспорт PDF",
        bg=INFO,
        fg=WHITE,
        command=_export_pdf
    ).pack(side="left", padx=5)

    # =================================================
    # TABLE
    # =================================================
    columns = ("entity", "action", "date")

    tree = ttk.Treeview(
        frame,
        columns=columns,
        show="headings",
        height=16
    )

    headings = {
        "entity": "Объект",
        "action": "Действие",
        "date": "Дата"
    }

    for col in columns:
        tree.heading(col, text=headings[col])
        tree.column(col, width=220, anchor="center")

    tree.pack(fill="both", expand=True, pady=10)

    _load_shipments(tree)


# =====================================================
# DATA
# =====================================================

def _load_shipments(tree):
    tree.delete(*tree.get_children())

    rows = list_history(entity_type="shipment")

    for r in rows:
        tree.insert(
            "",
            "end",
            values=(
                "Отгрузка",
                r["action"],
                r["created_at"]
            )
        )


# =====================================================
# ACTIONS
# =====================================================

def _add_order():
    messagebox.showinfo(
        "Заявка",
        "Окно «Заявка»\n(уже реализовано и будет подключено далее)"
    )


def _export_xlsx():
    path = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Excel files", "*.xlsx")]
    )
    if path:
        messagebox.showinfo("Экспорт", f"Экспорт XLSX:\n{path}")


def _export_pdf():
    path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")]
    )
    if path:
        messagebox.showinfo("Экспорт", f"Экспорт PDF:\n{path}")
