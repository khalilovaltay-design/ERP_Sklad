# ui/forms/seller_form.py

import tkinter as tk
from tkinter import messagebox
from ui.style import *
from services.sellers_service import create_seller, update_seller


class SellerForm(tk.Toplevel):
    def __init__(self, parent, seller=None):
        super().__init__(parent)
        self.seller = seller

        self.title("Продавец")
        self.geometry("520x520")
        self.configure(bg=BG)
        self.resizable(False, False)
        self.grab_set()

        self._build_form()

    def _build_form(self):
        container = tk.Frame(self, bg=BG)
        container.pack(fill="both", expand=True, padx=20, pady=20)

        title = "Добавить продавца" if not self.seller else "Редактировать продавца"
        tk.Label(container, text=title, font=FONT_H1, fg=WHITE, bg=BG).pack(anchor="w", pady=(0, 15))

        self.fields = {}

        self._field(container, "ИНН / БИН*", "inn_bin")
        self._field(container, "Название*", "name")
        self._field(container, "Страна", "country")
        self._field(container, "Email", "email")
        self._field(container, "Телефон", "phone")
        self._field(container, "Менеджер", "manager")
        self._field(container, "Адрес офиса", "office_address")
        self._field(container, "Адрес склада", "warehouse_address")
        self._field(container, "Комментарий", "comment", height=3)

        actions = tk.Frame(container, bg=BG)
        actions.pack(fill="x", pady=15)

        tk.Button(actions, text="Сохранить", bg=PRIMARY, fg=WHITE, width=15, command=self._save).pack(side="right", padx=5)
        tk.Button(actions, text="Отмена", width=15, command=self.destroy).pack(side="right")

        if self.seller:
            self._fill_data()

    def _field(self, parent, label, key, height=1):
        tk.Label(parent, text=label, fg=TEXT_MUTED, bg=BG, font=FONT_SMALL).pack(anchor="w")
        if height == 1:
            entry = tk.Entry(parent, font=FONT)
        else:
            entry = tk.Text(parent, font=FONT, height=height)

        entry.pack(fill="x", pady=(0, 8))
        self.fields[key] = entry

    def _fill_data(self):
        for key, widget in self.fields.items():
            value = self.seller.get(key, "")
            if isinstance(widget, tk.Text):
                widget.insert("1.0", value)
            else:
                widget.insert(0, value)

    def _collect_data(self):
        data = {}
        for key, widget in self.fields.items():
            if isinstance(widget, tk.Text):
                data[key] = widget.get("1.0", "end").strip()
            else:
                data[key] = widget.get().strip()
        return data

    def _save(self):
        data = self._collect_data()

        if not data["inn_bin"] or not data["name"]:
            messagebox.showerror("Ошибка", "ИНН/БИН и Название обязательны")
            return

        # HOOK ДЛЯ services/sellers_service

        messagebox.showinfo("Готово", "Данные проверены и готовы к сохранению")
        self.destroy()

def _save(self):
    data = self._collect_data()

    if not data["inn_bin"] or not data["name"]:
        messagebox.showerror("Ошибка", "ИНН/БИН и Название обязательны")
        return

    try:
        if self.seller:
            update_seller(self.seller["id"], data)
        else:
            create_seller(data)

        self.master.event_generate("<<DataChanged>>")
        self.destroy()

    except Exception as e:
        messagebox.showerror("Ошибка сохранения", str(e))
