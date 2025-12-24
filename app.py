import tkinter as tk
from database.schema import init_db
from ui.main_window import MainWindow

def main():
    init_db()
    root = tk.Tk()
    MainWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()
