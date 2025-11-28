import tkinter as tk
from tkinter import ttk
from productos import abrir_ventana_productos
from categorias import abrir_ventana_categorias
from productos_qr import abrir_ventana_productos_qr  


def abrir_principal():
    ventana = tk.Tk()
    ventana.title("Gestor de Productos")
    ventana.geometry("340x260")
    ventana.resizable(False, False)

    ttk.Label(
        ventana,
        text="Gestor de Productos y Categorías",
        font=("Arial", 12, "bold")
    ).pack(pady=15)

    ttk.Button(
        ventana,
        text="Productos con Código de Barras",
        command=abrir_ventana_productos
    ).pack(pady=10)

    ttk.Button(
        ventana,
        text="Productos con Código QR",
        command=abrir_ventana_productos_qr 
    ).pack(pady=10)

    ttk.Button(
        ventana,
        text="Gestionar Categorías",
        command=abrir_ventana_categorias
    ).pack(pady=10)

    ventana.mainloop()


abrir_principal()
