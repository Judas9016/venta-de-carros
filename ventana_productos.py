import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pandas as pd
from pathlib import Path
from nuevo_carro import abrir_ventana_nuevo_carro 

ARCHIVO_EXCEL = Path("catalogo_autos.xlsx")

def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

def crear_excel_si_no_existe():
    if not ARCHIVO_EXCEL.exists():
        data = [
            [100, "Lamborghini Urus", "Velocidad: 312km/h", "Motor: V8 biturbo de 4.0 litros","$6,000,000 MXN", "urus.png"],
            [101, "RAM 1500 TRX", "Velocidad: 190km/h", "Motor: V8 HEMI de 6.2 litros supercargado", "$2,700,000 MXN", "trx.png"],
            [102, "Mercedes-AMG G63", "Velocidad: 352km/h", "Motor:  V8 biturbo de 4.0 litros","$3,000,000 MXN", "amg.png"],
            [103, "Cupra Formentor", "Velocidad: 250 km/h", "Motor: 2.0 TSI de 310 HP", "$800,000 MXN", "cupra.png"],
            [104, "Cadillac CT6", "Velocidad: 250 km/h", "Motor: V8 Blackwing biturbo de 4.2 litros", "$325,000 MXN", "ct6.png"],
            [105, "Lincoln Nautilus", "Velocidad: 220 km/h", "Motor: 2.0L turboalimentado de 4 cilindros", "$1,500,000 MXN", "nautilus.png"],
        ]
        df = pd.DataFrame(data, columns=["Codigo", "Nombre", "Precio", "Imagen"])
        df.to_excel(ARCHIVO_EXCEL, index=False)

def abrir_ventana_productos(ventana_principal):
    crear_excel_si_no_existe()
    df = pd.read_excel(ARCHIVO_EXCEL)

    ventana_productos = tk.Toplevel(ventana_principal)
    ventana_productos.title("Catálogo de Camionetas")
    centrar_ventana(ventana_productos,1400,1000)
    ventana_productos.config(bg="#A14E00")

    # ---- BOTONES SUPERIORES ----
    frame_superior = tk.Frame(ventana_productos, bg="white")
    frame_superior.pack(pady=10)

    def abrir_nuevo():
        abrir_ventana_nuevo_carro(ventana_productos) 

    def editar():
        messagebox.showinfo("Editar", "Ventana en construcción")

    def eliminar():
        messagebox.showinfo("Eliminar", "Ventana en construcción")

    tk.Button(frame_superior, text="Nuevo", width=15, command=abrir_nuevo).grid(row=0, column=0, padx=10)
    tk.Button(frame_superior, text="Editar", width=15, command=editar).grid(row=0, column=1, padx=10)
    tk.Button(frame_superior, text="Eliminar", width=15, command=eliminar).grid(row=0, column=2, padx=10)

    #Aqui ya va el catalogo de carros
    tk.Label(ventana_productos, text="Catálogo de Camionetas",
             font=("Arial", 22, "bold"), bg="white").pack(pady=10)

    frame_botones = tk.Frame(ventana_productos, bg="white")
    frame_botones.pack(expand=True)

    imagenes_cargadas = []
    fila = 0
    columna = 0

    for _, row in df.iterrows():
        try:
            img = Image.open(row["Imagen"]).resize((160, 140))
            img_tk = ImageTk.PhotoImage(img)
        except:
            continue

        imagenes_cargadas.append(img_tk)

        def mostrar_info(codigo=row["Codigo"], nombre=row["Nombre"], precio=row["Precio"]):
            messagebox.showinfo(f"Carro {codigo}", f"{nombre}\nPrecio aprox: {precio}")

        boton = tk.Button(
            frame_botones,
            text=f"{row['Nombre']}",
            image=img_tk,
            compound="top",
            font=("Arial", 13, "bold"),
            command=mostrar_info
        )

        boton.grid(row=fila, column=columna, padx=25, pady=20)

        columna += 1
        if columna == 3:
            columna = 0
            fila += 1

    ventana_productos.imagenes = imagenes_cargadas

    tk.Button(ventana_productos, text="Salir", width=25,
              command=ventana_productos.destroy).pack(pady=10)
