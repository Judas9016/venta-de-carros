import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from barcode import EAN13
from barcode.writer import ImageWriter
from PIL import Image, ImageTk
import pandas as pd
import random

# Archivos y carpetas
ARCHIVO_EXCEL = Path("productos.xlsx")
ARCHIVO_CATEGORIAS = Path("categorias.xlsx")
CARPETA_BARCODES = Path("codBarras_Productos")
CARPETA_BARCODES.mkdir(exist_ok=True)

# Cargar o crear archivo de productos
if ARCHIVO_EXCEL.exists():
    df = pd.read_excel(ARCHIVO_EXCEL)
else:
    df = pd.DataFrame(columns=["Código", "Nombre", "Precio", "Categoría", "Ruta Imagen"])

# --- FUNCIÓN PRINCIPAL ---
def abrir_ventana_productos():
    global df
    ventana_prod = tk.Toplevel()
    ventana_prod.title("Registro de Productos")
    ventana_prod.geometry("420x380")
    ventana_prod.resizable(False, False)

    tk.Label(ventana_prod, text="Registro de Productos", font=("Arial", 13, "bold")).pack(pady=10)
    frame = tk.Frame(ventana_prod)
    frame.pack(pady=10)

    tk.Label(frame, text="Nombre del producto:").grid(row=0, column=0, sticky="w")
    entry_nombre = ttk.Entry(frame, width=30)
    entry_nombre.grid(row=0, column=1, pady=5)

    tk.Label(frame, text="Precio:").grid(row=1, column=0, sticky="w")
    entry_precio = ttk.Entry(frame, width=30)
    entry_precio.grid(row=1, column=1, pady=5)

    tk.Label(frame, text="Categoría:").grid(row=2, column=0, sticky="w")
    combo_categoria = ttk.Combobox(frame, width=28, state="readonly")

    # Cargar categorías
    if ARCHIVO_CATEGORIAS.exists():
        df_cat = pd.read_excel(ARCHIVO_CATEGORIAS)
        combo_categoria["values"] = [f"{row['Código']} - {row['Nombre']}" for _, row in df_cat.iterrows()]
    else:
        df_cat = pd.DataFrame(columns=["Código", "Nombre"])
    combo_categoria.grid(row=2, column=1, pady=5)

    # --- FUNCIÓN GUARDAR ---
    def guardar_producto():
        nonlocal combo_categoria, df_cat
        nombre = entry_nombre.get().strip()
        precio = entry_precio.get().strip()
        categoria = combo_categoria.get().strip()

        if not nombre or not precio or not categoria:
            messagebox.showwarning("Datos incompletos", "Por favor completa todos los campos.")
            return

        try:
            float(precio)
        except ValueError:
            messagebox.showerror("Error", "El precio debe ser un número.")
            return

        if nombre.lower() in df["Nombre"].astype(str).str.lower().values:
            messagebox.showerror("Duplicado", f"El producto '{nombre}' ya está registrado.")
            return

        # Prefijo de categoría
        prefijo = categoria.split(" - ")[0] if " - " in categoria else "000"
        prefijo = prefijo.zfill(3)  # Asegura 3 dígitos

        # Generar código EAN válido: 12 dígitos base (3 prefijo + 9 random)
        while True:
            codigo_random = str(random.randint(10**8, 10**9 - 1))
            codigo = prefijo + codigo_random
            if codigo not in df["Código"].astype(str).values:
                break

        # Generar imagen de código de barras
        nombre_archivo = f"{nombre.replace(' ', '_')}_{codigo}.png"
        ruta_imagen = CARPETA_BARCODES / nombre_archivo
        codigo_barras = EAN13(codigo, writer=ImageWriter())
        codigo_barras.save(str(ruta_imagen.with_suffix("")))
        ruta_imagen_real = ruta_imagen.with_suffix("")

        # Agregar registro a Excel
        nuevo = pd.DataFrame({
            "Código": [codigo],
            "Nombre": [nombre],
            "Precio": [precio],
            "Categoría": [categoria],
            "Ruta Imagen": [str(ruta_imagen_real)]
        })
        df_nuevo = pd.concat([df, nuevo], ignore_index=True)
        df_nuevo.to_excel(ARCHIVO_EXCEL, index=False)
        df[:] = df_nuevo  # Actualiza el DataFrame en memoria

        mostrar_codigo(codigo, ruta_imagen_real, nombre, precio, categoria)
        messagebox.showinfo("Guardado", f"Producto '{nombre}' registrado correctamente.")

        # Limpiar campos
        entry_nombre.delete(0, tk.END)
        entry_precio.delete(0, tk.END)
        combo_categoria.set("")

    ttk.Button(ventana_prod, text="Guardar Producto", command=guardar_producto).pack(pady=15)

# --- FUNCIÓN MOSTRAR CÓDIGO ---
def mostrar_codigo(codigo, ruta_imagen, nombre, precio, categoria):
    ventana_popup = tk.Toplevel()
    ventana_popup.title("Código de barras generado")
    ventana_popup.geometry("400x450")
    ventana_popup.resizable(False, False)

    tk.Label(ventana_popup, text="Producto guardado exitosamente", font=("Arial", 11, "bold")).pack(pady=10)
    tk.Label(ventana_popup, text=f"Código: {codigo}", font=("Arial", 11)).pack()
    tk.Label(ventana_popup, text=f"Nombre: {nombre}").pack()
    tk.Label(ventana_popup, text=f"Precio: ${precio}").pack()
    tk.Label(ventana_popup, text=f"Categoría: {categoria}").pack(pady=(0, 10))

    try:
        img = Image.open(str(ruta_imagen) + ".png")
        img = img.resize((280, 120))
        img_tk = ImageTk.PhotoImage(img)
        lbl_img = tk.Label(ventana_popup, image=img_tk)
        lbl_img.image = img_tk
        lbl_img.pack(pady=10)
    except Exception:
        tk.Label(ventana_popup, text="No se pudo mostrar la imagen del código.").pack(pady=10)
