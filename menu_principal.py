import tkinter as tk
from ventana_productos import abrir_ventana_productos
from ventana_clientes import abrir_ventana_clientes
from ventana_ventas import abrir_ventana_ventas

def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

def abrir_menu_principal():
    ventana_menu = tk.Tk()
    ventana_menu.title("Menú principal")
    centrar_ventana(ventana_menu,800,600)
    ventana_menu.config(bg="#880000")

    tk.Label(ventana_menu, text="Bienvenido", font=("Arial", 20, "bold")).pack(pady=20)

    # Funciones 
    def abrir_productos():
        abrir_ventana_productos(ventana_menu)

    def abrir_clientes():
        abrir_ventana_clientes(ventana_menu)

    def abrir_ventas():
        abrir_ventana_ventas(ventana_menu)

    tk.Button(ventana_menu, text="Productos", width=25, command=abrir_productos).pack(pady=10)
    tk.Button(ventana_menu, text="Clientes", width=25, command=abrir_clientes).pack(pady=10)
    tk.Button(ventana_menu, text="Ventas", width=25, command=abrir_ventas).pack(pady=10)
    tk.Button(ventana_menu, text="Salir", width=25, command=ventana_menu.destroy).pack(pady=10)

    ventana_menu.mainloop()
