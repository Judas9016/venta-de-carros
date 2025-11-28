import tkinter as tk
from tkinter import messagebox, ttk
import pandas as pd
from pathlib import Path

ARCHIVO_CATEGORIAS = Path("categorias.xlsx")

# Cargar o crear Excel
if ARCHIVO_CATEGORIAS.exists():
    df_cat = pd.read_excel(ARCHIVO_CATEGORIAS)
else:
    df_cat = pd.DataFrame(columns=["Código", "Nombre"])

def abrir_ventana_categorias():
    global df_cat

    ventana_cat = tk.Toplevel()
    ventana_cat.title("Registro de Categorías")
    ventana_cat.geometry("400x250")
    ventana_cat.resizable(False, False)

    tk.Label(ventana_cat, text="Registro de Categorías", font=("Arial", 13, "bold")).pack(pady=10)
    frame = tk.Frame(ventana_cat)
    frame.pack(pady=10)

    tk.Label(frame, text="Nombre de la categoría:").grid(row=0, column=0, sticky="w")
    entry_nombre = ttk.Entry(frame, width=30)
    entry_nombre.grid(row=0, column=1, pady=5)

    def guardar_categoria():
        global df_cat
        nombre = entry_nombre.get().strip()
        if not nombre:
            messagebox.showwarning("Dato faltante", "Escribe un nombre de categoría.")
            return

        # Código incremental de 3 dígitos
        if len(df_cat) > 0:
            ultimo_codigo = str(df_cat["Código"].iloc[-1]).zfill(3)
            nuevo_codigo = str(int(ultimo_codigo) + 1).zfill(3)
        else:
            nuevo_codigo = "001"

        nuevo = pd.DataFrame({"Código": [nuevo_codigo], "Nombre": [nombre]})
        df_cat = pd.concat([df_cat, nuevo], ignore_index=True)
        df_cat.to_excel(ARCHIVO_CATEGORIAS, index=False)

        messagebox.showinfo("Guardado", f"Categoría '{nombre}' registrada con código {nuevo_codigo}.")
        entry_nombre.delete(0, tk.END)

    ttk.Button(ventana_cat, text="Guardar", command=guardar_categoria).pack(pady=15)
