import tkinter as tk
from tkinter import messagebox
from config import APP_NAME, APP_VERSION, AUTHOR

class About:
    """
    Janela Sobre.
    """
    @staticmethod
    def show():
        msg = f"{APP_NAME}\nVersão: {APP_VERSION}\n\nAutor: {AUTHOR}\n\n" \
              "Software desenvolvido para modelagem matemática de pandemias\n" \
              "utilizando a biblioteca LTStatist2."
        messagebox.showinfo("Sobre", msg)
