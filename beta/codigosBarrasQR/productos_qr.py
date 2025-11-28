import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
import pandas as pd
import qrcode
from PIL import Image, ImageTk
import random

ARCHIVO_EXCEL = Path("productos_qr.xlsx")
ARCHIVO_CATEGORIAS = Path("categorias.xlsx")
CARPETA_QR = Path("codQR_Productos")
CARPETA_QR.mkdir(exist_ok=True)

# Crear o cargar Excel
if ARCHIVO_EXCEL.exists():
    df = pd.read_excel(ARCHIVO_EXCEL)
else:
    df = pd.DataFrame(columns=["Código", "Nombre", "Precio", "Categoría", "Ruta Imagen"])

def abrir_ventana_productos_qr():
    global df
    ventana_qr = tk.Toplevel()
    ventana_qr.title("Registro de Productos con QR")
    ventana_qr.geometry("420x380")
    ventana_qr.resizable(False, False)

    tk.Label(ventana_qr, text="Registro de Productos con QR", font=("Arial", 13, "bold")).pack(pady=10)
    frame = tk.Frame(ventana_qr)
    frame.pack(pady=10)

    # Nombre
    tk.Label(frame, text="Nombre del producto:").grid(row=0, column=0, sticky="w")
    entry_nombre = ttk.Entry(frame, width=30)
    entry_nombre.grid(row=0, column=1, pady=5)

    # Precio
    tk.Label(frame, text="Precio:").grid(row=1, column=0, sticky="w")
    entry_precio = ttk.Entry(frame, width=30)
    entry_precio.grid(row=1, column=1, pady=5)

    # Categoría
    tk.Label(frame, text="Categoría:").grid(row=2, column=0, sticky="w")
    combo_categoria = ttk.Combobox(frame, width=28, state="readonly")

    # Cargar categorías
    if ARCHIVO_CATEGORIAS.exists():
        try:
            df_cat = pd.read_excel(ARCHIVO_CATEGORIAS)
            if not df_cat.empty and "Código" in df_cat.columns and "Nombre" in df_cat.columns:
                combo_categoria["values"] = [
                    f"{row['Código']} - {row['Nombre']}" for _, row in df_cat.iterrows()
                ]
            else:
                combo_categoria["values"] = ["(No hay categorías registradas)"]
        except Exception as e:
            combo_categoria["values"] = [f"(Error al leer categorías: {e})"]
    else:
        combo_categoria["values"] = ["(Archivo categorias.xlsx no encontrado)"]

    combo_categoria.grid(row=2, column=1, pady=5)

    # Guardar producto con QR
    def guardar_producto_qr():
        nombre = entry_nombre.get().strip()
        precio = entry_precio.get().strip()
        categoria = combo_categoria.get()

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

        # Generar código único
        prefijo = categoria.split(" - ")[0] if " - " in categoria else "000"

        while True:
            codigo_random = str(random.randint(10**8, 10**9 - 1))
            codigo = prefijo + codigo_random
            if codigo not in df["Código"].astype(str).values:
                break

        # Crear QR
        qr_data = f"Producto: {nombre}\nPrecio: ${precio}\nCategoría: {categoria}\nCódigo: {codigo}"
        img_qr = qrcode.make(qr_data)

        nombre_archivo = f"{nombre.replace(' ', '_')}_{codigo}.png"
        ruta_imagen = CARPETA_QR / nombre_archivo
        img_qr.save(ruta_imagen)

        nuevo = pd.DataFrame({
            "Código": [codigo],
            "Nombre": [nombre],
            "Precio": [precio],
            "Categoría": [categoria],
            "Ruta Imagen": [str(ruta_imagen)]
        })
        df_final = pd.concat([df, nuevo], ignore_index=True)
        df_final.to_excel(ARCHIVO_EXCEL, index=False)

        mostrar_qr(codigo, ruta_imagen, nombre, precio, categoria)
        messagebox.showinfo("Guardado", f"Producto '{nombre}' registrado correctamente.")
        entry_nombre.delete(0, tk.END)
        entry_precio.delete(0, tk.END)
        combo_categoria.set("")

    ttk.Button(ventana_qr, text="Guardar Producto con QR", command=guardar_producto_qr).pack(pady=15)

def mostrar_qr(codigo, ruta_imagen, nombre, precio, categoria):
    ventana_popup = tk.Toplevel()
    ventana_popup.title("QR generado")
    ventana_popup.geometry("400x450")

    tk.Label(ventana_popup, text="Producto guardado exitosamente", font=("Arial", 11, "bold")).pack(pady=10)
    tk.Label(ventana_popup, text=f"Código: {codigo}", font=("Arial", 11)).pack()
    tk.Label(ventana_popup, text=f"Nombre: {nombre}").pack()
    tk.Label(ventana_popup, text=f"Precio: ${precio}").pack()
    tk.Label(ventana_popup, text=f"Categoría: {categoria}").pack(pady=(0, 10))

    try:
        img = Image.open(ruta_imagen)
        img = img.resize((220, 220))
        img_tk = ImageTk.PhotoImage(img)
        lbl_img = tk.Label(ventana_popup, image=img_tk)
        lbl_img.image = img_tk
        lbl_img.pack(pady=10)
    except Exception:
        tk.Label(ventana_popup, text="No se pudo mostrar la imagen del QR.").pack(pady=10)
