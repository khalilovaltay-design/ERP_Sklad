# ui/orders.py
import tkinter as tk
from tkinter import ttk, messagebox
from ui.style import *
from services.order_prepare_service import prepare_order
from services.shipment_service import create_shipment

GREEN_BG = "#14532d"

class OrderWindow(tk.Toplevel):
    def __init__(self, parent, customers, warehouses):
        super().__init__(parent)
        self.title("Заявка")
        self.geometry("1200x700")
        self.configure(bg=BG)
        self.grab_set()

        self.customers = customers        # [(id, name)]
        self.warehouses = warehouses      # [address]
        self.rows = []

        self._header()
        self._table()
        self._footer()

    def _header(self):
        top = tk.Frame(self, bg=BG)
        top.pack(fill="x", padx=20, pady=10)

        tk.Label(top, text="Покупатель", fg=TEXT, bg=BG).pack(side="left")
        self.customer = ttk.Combobox(top, values=[c[1] for c in self.customers], width=30)
        self.customer.pack(side="left", padx=5)

        tk.Label(top, text="Адрес доставки", fg=TEXT, bg=BG).pack(side="left", padx=(20,5))
        self.warehouse = ttk.Combobox(top, values=self.warehouses, width=30)
        self.warehouse.pack(side="left")

        tk.Label(top, text="Дата", fg=TEXT, bg=BG).pack(side="right")
        tk.Label(top, text="авто", fg=TEXT_MUTED, bg=BG).pack(side="right", padx=5)

    def _table(self):
        frame = tk.Frame(self, bg=BG)
        frame.pack(fill="both", expand=True, padx=20, pady=10)

        cols = (
            "brand","batch","expiry","unit_qty","packages",
            "available","actual","price","sum"
        )
        self.table = ttk.Treeview(frame, columns=cols, show="headings", height=12)
        for c, t in zip(cols, ["Бренд","Серия","Срок","Ед/уп","Упаковок",
                               "Остаток","Факт","Цена","Сумма"]):
            self.table.heading(c, text=t)
            self.table.column(c, width=120, anchor="center")
        self.table.pack(fill="both", expand=True)

        # кнопки строк
        btns = tk.Frame(frame, bg=BG)
        btns.pack(fill="x", pady=5)
        tk.Button(btns, text="➕ Добавить строку", bg=PRIMARY, fg=WHITE,
                  command=self.add_row).pack(side="left")
        tk.Button(btns, text="🗑 Удалить строку", bg=DANGER,
                  command=self.del_row).pack(side="left", padx=5)
        tk.Button(btns, text="🔄 Пересчитать", bg=INFO,
                  command=self.recalc).pack(side="left", padx=5)

    def _footer(self):
        bottom = tk.Frame(self, bg=BG)
        bottom.pack(fill="x", padx=20, pady=10)

        self.total_lbl = tk.Label(bottom, text="Итого: 0", fg=WHITE, bg=BG, font=FONT_H1)
        self.total_lbl.pack(side="left")

        tk.Button(bottom, text="🟢 Добавить в историю отгрузки",
                  bg=PRIMARY, fg=WHITE, width=30,
                  command=self.commit).pack(side="right")

    # -------- actions --------
    def add_row(self):
        # зелёная зона — пользователь потом отредактирует
        self.table.insert("", "end", values=("", "", "", 0, 0, 0, 0, 0, 0))

    def del_row(self):
        sel = self.table.selection()
        for i in sel:
            self.table.delete(i)

    def recalc(self):
        if not self.customer.get():
            messagebox.showwarning("Внимание", "Выберите покупателя")
            return
        customer_id = next(c[0] for c in self.customers if c[1]==self.customer.get())

        rows = []
        for iid in self.table.get_children():
            v = self.table.item(iid)["values"]
            rows.append({
                "brand": v[0],
                "batch": v[1],
                "expiry_date": v[2],
                "unit_qty": int(v[3]),
                "packages": int(v[4]),
            })

        result = prepare_order(customer_id, rows)
        total = 0
        for iid, r in zip(self.table.get_children(), result["rows"]):
            self.table.item(iid, values=(
                r["brand"], r["batch"], r["expiry_date"],
                r["unit_qty"], r["packages"],
                r["available_qty"], r["actual_qty"],
                r["price_with_vat"], r["price_sum"]
            ))
            total += r["price_sum"]

        self.total_lbl.config(text=f"Итого: {total}")

    def commit(self):
        if not (self.customer.get() and self.warehouse.get()):
            messagebox.showerror("Ошибка", "Заполните покупателя и адрес")
            return

        customer_id = next(c[0] for c in self.customers if c[1]==self.customer.get())
        items = []
        for v in (self.table.item(i)["values"] for i in self.table.get_children()):
            if int(v[6]) <= 0:  # фактическое
                continue
            items.append({
                "brand": v[0],
                "batch": v[1],
                "expiry_date": v[2],
                "unit_qty": int(v[3]),
                "packages": int(v[4]),
                "price_with_vat": float(v[7])
            })

        if not items:
            messagebox.showwarning("Внимание", "Нет строк к отгрузке")
            return

        create_shipment(customer_id, self.warehouse.get(), items)
        self.master.event_generate("<<DataChanged>>")
        self.destroy()
