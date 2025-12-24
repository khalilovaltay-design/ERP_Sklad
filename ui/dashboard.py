# ui/dashboard.py

import tkinter as tk
from ui.style import *


def dashboard_view(parent):
    frame = tk.Frame(parent, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    tk.Label(
        frame,
        text="Dashboard",
        font=FONT_H1,
        fg=WHITE,
        bg=BG
    ).pack(anchor="w", pady=(0, 20))

    cards = tk.Frame(frame, bg=BG)
    cards.pack(fill="x")

    _card(cards, "Покупатели", "—", PRIMARY)
    _card(cards, "Продавцы", "—", INFO)
    _card(cards, "События", "—", WARNING)


def _card(parent, title, value, color):
    card = tk.Frame(parent, bg=CARD, width=220, height=120)
    card.pack(side="left", padx=10)
    card.pack_propagate(False)

    tk.Label(card, text=title, fg=TEXT_MUTED, bg=CARD, font=FONT).pack(pady=(20, 5))
    tk.Label(card, text=value, fg=color, bg=CARD, font=("Arial", 24, "bold")).pack()
