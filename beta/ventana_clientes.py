import tkinter as tk
from tkinter import messagebox
from openpyxl import Workbook, load_workbook
import os

# ----------------------------
# Función para centrar ventana
# ----------------------------
def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")




# ----------------------------
# Función para guardar en Excel
# ----------------------------
def guardar_en_excel(nombre, apellido1, apellido2, correo):
    archivo = "clientes.xlsx"

    # Si el archivo existe, lo carga. Si no existe, lo crea.
    if os.path.exists(archivo):
        wb = load_workbook(archivo)
        ws = wb.active
    else:
        wb = Workbook()
        ws = wb.active
        ws.append(["Nombre", "Apellido Paterno", "Apellido Materno", "Correo"])

    # Añadir el cliente
    ws.append([nombre, apellido1, apellido2, correo])

    # Guardar
    wb.save(archivo)


# ----------------------------
# Ventana de clientes
# ----------------------------
def abrir_ventana_clientes(ventana_principal):
    ventana_clientes = tk.Tk()
    ventana_clientes.title("Registro")
    ventana_clientes.geometry("300x450")

    tk.Label(ventana_clientes, text="Registro de clientes", font=("Arial", 20)).pack(pady=10)

    tk.Label(ventana_clientes, text="Nombre:").pack()
    entry_nombre = tk.Entry(ventana_clientes)
    entry_nombre.pack()

    tk.Label(ventana_clientes, text="Apellido Paterno:").pack()
    entry_apellido1 = tk.Entry(ventana_clientes)
    entry_apellido1.pack()

    tk.Label(ventana_clientes, text="Apellido Materno:").pack()
    entry_apellido2 = tk.Entry(ventana_clientes)
    entry_apellido2.pack()

    tk.Label(ventana_clientes, text="Correo Electrónico:").pack()
    entry_correo = tk.Entry(ventana_clientes)
    entry_correo.pack()

    # ----------------------------
    # Función registrar cliente
    # ----------------------------
    def registrar_cliente():
        nombre = entry_nombre.get()
        apellido1 = entry_apellido1.get()
        apellido2 = entry_apellido2.get()
        correo = entry_correo.get()

        # Validación
        if not nombre.strip() or not apellido1.strip() or not apellido2.strip() or not correo.strip():
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        # Guardar en Excel
        guardar_en_excel(nombre, apellido1, apellido2, correo)

        messagebox.showinfo(
            "Registro exitoso",
            f"Gracias por registrarse, {nombre} {apellido1} {apellido2}"
        )

        # Limpiar entradas
        entry_nombre.delete(0, tk.END)
        entry_apellido1.delete(0, tk.END)
        entry_apellido2.delete(0, tk.END)
        entry_correo.delete(0, tk.END)


    tk.Button(ventana_clientes, text="Registrar", font=("Arial", 12, "bold"),
              command=registrar_cliente).pack(pady=15)

    tk.Button(ventana_clientes, text="Salir", font=("Arial", 12, "bold"),
              command=ventana_clientes.destroy).pack(pady=10)

    ventana_clientes.mainloop()
