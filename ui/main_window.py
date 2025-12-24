# ui/main_window.py
# =====================================================
# MAIN WINDOW (SMART WAREHOUSE)
# =====================================================

import tkinter as tk
from ui.stock import stock_view

from ui.style import *

# VIEWS
from ui.dashboard import dashboard_view
from ui.customers import customers_view
from ui.sellers import sellers_view
from ui.stock import stock_view                 # База остатков / Приход
from ui.prices import prices_view               # Цены для покупателя
from ui.shipments import shipments_view         # История отгрузки + Заявка
from ui.history import history_view              # Общая история (audit)
from ui.import_export import import_export_view


class MainWindow:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Smart Warehouse ERP")
        self.root.geometry("1400x800")
        self.root.minsize(1200, 700)
        self.root.configure(bg=BG)

        self._build_layout()
        self.show_view(dashboard_view)

    # =================================================
    # LAYOUT
    # =================================================
    def _build_layout(self):
        # ---------- SIDEBAR ----------
        self.sidebar = tk.Frame(self.root, bg=SIDEBAR, width=240)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # ---------- LOGO ----------
        tk.Label(
            self.sidebar,
            text="SMART\nWAREHOUSE",
            bg=SIDEBAR,
            fg=WHITE,
            font=FONT_H1,
            justify="left"
        ).pack(pady=(20, 30), padx=20, anchor="w")

        # ---------- NAVIGATION ----------
        self._nav_button("📊 Dashboard", dashboard_view)
        self._nav_button("📦 База остатков", stock_view)
        self._nav_button("🧾 Заявки / Отгрузки", shipments_view)
        self._nav_button("💰 Цены", prices_view)

        self._nav_separator()

        self._nav_button("👥 Покупатели", customers_view)
        self._nav_button("🏭 Продавцы", sellers_view)

        self._nav_separator()

        self._nav_button("📜 История", history_view)
        self._nav_button("📤 Импорт / Экспорт", import_export_view)

        # ---------- FOOTER ----------
        tk.Label(
            self.sidebar,
            text="v1.0 • ERP",
            bg=SIDEBAR,
            fg=TEXT_MUTED,
            font=FONT_SMALL
        ).pack(side="bottom", pady=15)

        # ---------- CONTENT ----------
        self.content = tk.Frame(self.root, bg=BG)
        self.content.pack(side="right", fill="both", expand=True)

    # =================================================
    # NAV BUTTON
    # =================================================
    def _nav_button(self, text, view_func):
        btn = tk.Button(
            self.sidebar,
            text=text,
            font=FONT,
            fg=TEXT,
            bg=SIDEBAR,
            activebackground=SIDEBAR_ACTIVE,
            activeforeground=WHITE,
            relief="flat",
            anchor="w",
            padx=20,
            pady=10,
            command=lambda: self.show_view(view_func)
        )
        btn.pack(fill="x")

    def _nav_separator(self):
        tk.Frame(self.sidebar, height=1, bg=SIDEBAR_BORDER).pack(
            fill="x", padx=15, pady=10
        )

    # =================================================
    # VIEW SWITCHER
    # =================================================
    def show_view(self, view_func):
        for widget in self.content.winfo_children():
            widget.destroy()

        try:
            view_func(self.content)
        except TypeError:
            # если view требует parent + параметры
            view_func(self.content)

