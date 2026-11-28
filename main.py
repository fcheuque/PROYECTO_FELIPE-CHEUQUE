import tkinter as tk
from models.database import inicializar_bd
from ui.app import EstacionamientoApp


def main():
    inicializar_bd()
    root = tk.Tk()
    app = EstacionamientoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
