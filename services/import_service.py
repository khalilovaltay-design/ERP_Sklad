# services/import_service.py

import pandas as pd
from services.customers_service import create_customer
from services.sellers_service import create_seller


class ImportResult:
    def __init__(self):
        self.success = 0
        self.errors = []  # [(row, message)]


def import_customers_xlsx(path: str) -> ImportResult:
    result = ImportResult()
    df = pd.read_excel(path)

    required = ["inn_bin", "name"]
    for col in required:
        if col not in df.columns:
            raise ValueError(f"Отсутствует колонка: {col}")

    for idx, row in df.iterrows():
        try:
            data = {
                "inn_bin": str(row.get("inn_bin", "")).strip(),
                "name": str(row.get("name", "")).strip(),
                "email": row.get("email"),
                "phone": row.get("phone"),
                "manager": row.get("manager"),
                "office_address": row.get("office_address"),
                "delivery_address": row.get("delivery_address"),
                "comment": row.get("comment"),
            }
            create_customer(data)
            result.success += 1
        except Exception as e:
            result.errors.append((idx + 2, str(e)))  # +2 = Excel строка

    return result


def import_sellers_xlsx(path: str) -> ImportResult:
    result = ImportResult()
    df = pd.read_excel(path)

    required = ["inn_bin", "name"]
    for col in required:
        if col not in df.columns:
            raise ValueError(f"Отсутствует колонка: {col}")

    for idx, row in df.iterrows():
        try:
            data = {
                "inn_bin": str(row.get("inn_bin", "")).strip(),
                "name": str(row.get("name", "")).strip(),
                "country": row.get("country"),
                "email": row.get("email"),
                "phone": row.get("phone"),
                "manager": row.get("manager"),
                "office_address": row.get("office_address"),
                "warehouse_address": row.get("warehouse_address"),
                "comment": row.get("comment"),
            }
            create_seller(data)
            result.success += 1
        except Exception as e:
            result.errors.append((idx + 2, str(e)))

    return result


# ui/import_export.py

import tkinter as tk
from tkinter import filedialog, messagebox
from ui.style import *
from services.import_service import import_customers_xlsx, import_sellers_xlsx
from services.export_service import (
    export_customers_xlsx,
    export_sellers_xlsx,
    export_history_xlsx
)


def import_export_view(parent):
    frame = tk.Frame(parent, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    tk.Label(frame, text="Импорт / Экспорт", font=FONT_TITLE, fg=WHITE, bg=BG).pack(anchor="w", pady=(0, 20))

    # -------- IMPORT --------
    tk.Label(frame, text="Импорт", fg=TEXT_MUTED, bg=BG).pack(anchor="w")

    tk.Button(frame, text="📥 Импорт покупателей", bg=PRIMARY, fg=WHITE,
              command=lambda: _import_customers(parent)).pack(pady=5, anchor="w")

    tk.Button(frame, text="📥 Импорт продавцов", bg=PRIMARY, fg=WHITE,
              command=lambda: _import_sellers(parent)).pack(pady=5, anchor="w")

    # -------- EXPORT --------
    tk.Label(frame, text="Экспорт", fg=TEXT_MUTED, bg=BG).pack(anchor="w", pady=(20, 5))

    tk.Button(frame, text="📤 Экспорт покупателей", bg=INFO,
              command=export_customers).pack(pady=5, anchor="w")

    tk.Button(frame, text="📤 Экспорт продавцов", bg=INFO,
              command=export_sellers).pack(pady=5, anchor="w")

    tk.Button(frame, text="📤 Экспорт истории", bg=INFO,
              command=export_history).pack(pady=5, anchor="w")


def _import_customers(parent):
    path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx")])
    if not path:
        return

    result = import_customers_xlsx(path)
    parent.event_generate("<<DataChanged>>")

    messagebox.showinfo(
        "Импорт завершён",
        f"Успешно: {result.success}\nОшибки: {len(result.errors)}"
    )


def _import_sellers(parent):
    path = filedialog.askopenfilename(filetypes=[("Excel files", "*.xlsx")])
    if not path:
        return

    result = import_sellers_xlsx(path)
    parent.event_generate("<<DataChanged>>")

    messagebox.showinfo(
        "Импорт завершён",
        f"Успешно: {result.success}\nОшибки: {len(result.errors)}"
    )


def export_customers():
    path = filedialog.asksaveasfilename(defaultextension=".xlsx")
    if path:
        export_customers_xlsx(path)


def export_sellers():
    path = filedialog.asksaveasfilename(defaultextension=".xlsx")
    if path:
        export_sellers_xlsx(path)


def export_history():
    path = filedialog.asksaveasfilename(defaultextension=".xlsx")
    if path:
        export_history_xlsx(path)
