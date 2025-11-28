import tkinter as tk
from tkinter import messagebox
from menu_principal import abrir_menu_principal
from PIL import Image, ImageTk
import os

def validar_login():
    usuario = entry_usuario.get()
    contrasena = entry_contrasena.get()

    if usuario == "fer" and contrasena == "12":
        messagebox.showinfo("Acceso permitido", "Inicio de sesión exitoso")
        ventana_login.destroy()
        abrir_menu_principal()
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")

def configurar_fondo(ventana, ruta_imagen):
    """Carga y coloca una imagen de fondo en la ventana."""
    
    if not os.path.exists(ruta_imagen):
        print(f"Error: No se encontró el archivo de imagen en la ruta: {ruta_imagen}")
        return

    imagen_pil = Image.open(ruta_imagen)
    
    ventana.fondo_tk = ImageTk.PhotoImage(imagen_pil)

    label_fondo = tk.Label(ventana, image=ventana.fondo_tk)
    
    label_fondo.place(x=0, y=0, relwidth=1, relheight=1)

    return label_fondo

def centrar_ventana(ventana, ancho, alto):
    ventana.update_idletasks()
    x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
    y = (ventana.winfo_screenheight() // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

ventana_login = tk.Tk()
ventana_login.title("Inicio de Sesión")
centrar_ventana(ventana_login,800,600)

RUTA_IMAGEN = "logo.jpg"

label_fondo = configurar_fondo(ventana_login, RUTA_IMAGEN)

tk.Label(ventana_login, text="Usuario:").pack(pady=5)
entry_usuario = tk.Entry(ventana_login)
entry_usuario.pack(pady=5)

tk.Label(ventana_login, text="Contraseña:").pack(pady=5)
entry_contrasena = tk.Entry(ventana_login, show="*")
entry_contrasena.pack(pady=5)

tk.Button(ventana_login, text="Iniciar Sesión", command=validar_login).pack(pady=10)

ventana_login.mainloop()