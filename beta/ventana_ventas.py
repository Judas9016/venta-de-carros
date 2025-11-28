import tkinter as tk
from tkinter import messagebox

def abrir_ventana_ventas(ventana_principal):
    ventana_ventas = tk.Toplevel(ventana_principal)
    ventana_ventas.title("Ventas")
    ventana_ventas.geometry("300x350")

    tk.Label(ventana_ventas, text="Ventana de Ventas", font=("Arial", 16, "bold")).pack(pady=20)

    tk.Label(ventana_ventas, text="Nombre:").pack(pady=5)
    entry_nombre = tk.Entry(ventana_ventas, width=30)
    entry_nombre.pack(pady=5)

    tk.Label(ventana_ventas, text="Nombre del Producto:").pack(pady=5)
    entry_producto = tk.Entry(ventana_ventas, width=30)
    entry_producto.pack(pady=5)

    def pagar_producto():
        nombre = entry_nombre.get()
        producto = entry_producto.get()

        if not nombre.strip() or not producto.strip():
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        messagebox.showinfo("Gracias por comprar con nosotros", f"Te llegara la factura a tu correo {nombre}")

    tk.Button(ventana_ventas, text="Pagar", font=("Arial", 10, "bold"), command=pagar_producto).pack(pady=10)
    tk.Button(ventana_ventas, text="Salir", font=("Arial", 10, "bold"), command=ventana_ventas.destroy).pack(pady=10) 

    ventana_ventas.mainloop()
