# ui/import_export.py

import tkinter as tk
from ui.style import *


def import_export_view(parent):
    frame = tk.Frame(parent, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=20)

    tk.Label(
        frame,
        text="Импорт / Экспорт",
        font=FONT_TITLE,
        fg=WHITE,
        bg=BG
    ).pack(anchor="w", pady=(0, 20))

    tk.Button(frame, text="📥 Импорт из Excel", bg=PRIMARY, fg=WHITE, width=30).pack(pady=5)
    tk.Button(frame, text="📤 Экспорт в Excel", bg=INFO, width=30).pack(pady=5)
