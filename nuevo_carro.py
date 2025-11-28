import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from pathlib import Path

ARCHIVO_EXCEL = Path("catalogo_autos.xlsx")

def abrir_ventana_nuevo_carro(padre):
    try:
        df = pd.read_excel(ARCHIVO_EXCEL)
        if "Codigo" not in df.columns:
            raise Exception
    except:
        df = pd.DataFrame(columns=["Codigo", "Nombre", "Velocidad", "Motor", "Precio", "Imagen"])
        df.to_excel(ARCHIVO_EXCEL, index=False)

    if df.empty:
        nuevo_codigo = 100
    else:
        nuevo_codigo = int(df["Codigo"].max()) + 1

    ventana_nuevo = tk.Toplevel(padre)
    ventana_nuevo.title("Nuevo Carro")
    ventana_nuevo.geometry("400x350")
    ventana_nuevo.configure(bg="white")

    tk.Label(ventana_nuevo, text="Registrar Nuevo Carro",
             font=("Arial", 16, "bold"), bg="white").pack(pady=15)

    frame = tk.Frame(ventana_nuevo, bg="white")
    frame.pack(pady=10)

    tk.Label(frame, text="Código:", bg="white", anchor="w").grid(row=0, column=0, sticky="w", pady=5)
    entry_codigo = tk.Entry(frame)
    entry_codigo.grid(row=0, column=1, pady=5)
    entry_codigo.insert(0, str(nuevo_codigo))
    entry_codigo.config(state="readonly")

    tk.Label(frame, text="Nombre:", bg="white", anchor="w").grid(row=1, column=0, sticky="w", pady=5)
    entry_nombre = tk.Entry(frame, width=25)
    entry_nombre.grid(row=1, column=1, pady=5)

    tk.Label(frame, text="Velocidad:", bg="white", anchor="w").grid(row=2, column=0, sticky="w", pady=5)
    entry_velocidad = tk.Entry(frame, width=25)
    entry_velocidad.grid(row=2, column=1, pady=5)

    tk.Label(frame, text="Motor:", bg="white", anchor="w").grid(row=3, column=0, sticky="w", pady=5)
    entry_motor = tk.Entry(frame, width=25)
    entry_motor.grid(row=3, column=1, pady=5)

    tk.Label(frame, text="Precio:", bg="white", anchor="w").grid(row=4, column=0, sticky="w", pady=5)
    entry_precio = tk.Entry(frame, width=25)
    entry_precio.grid(row=4, column=1, pady=5)

    tk.Label(frame, text="Imagen (archivo.png):", bg="white", anchor="w").grid(row=5, column=0, sticky="w", pady=5)
    entry_imagen = tk.Entry(frame, width=25)
    entry_imagen.grid(row=5, column=1, pady=5)

    def guardar():
        nombre = entry_nombre.get().strip()
        velocidad = entry_velocidad.get().strip()
        motor = entry_motor.get().strip()
        precio = entry_precio.get().strip()
        imagen = entry_imagen.get().strip()

        if not nombre or not precio or not imagen:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        nuevo_registro = pd.DataFrame([{
            "Codigo": nuevo_codigo,
            "Nombre": nombre,
            "Velocidad": velocidad,
            "Motor": motor,         
            "Precio": precio,
            "Imagen": imagen
        }])

        df_actualizado = pd.concat([df, nuevo_registro], ignore_index=True)
        df_actualizado.to_excel(ARCHIVO_EXCEL, index=False)

        messagebox.showinfo("Éxito", "Carro registrado correctamente")
        ventana_nuevo.destroy()

    tk.Button(ventana_nuevo, text="Guardar", width=20,
              command=guardar).pack(pady=15)

    tk.Button(ventana_nuevo, text="Cancelar", width=20,
              command=ventana_nuevo.destroy).pack(pady=5)
