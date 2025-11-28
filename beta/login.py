import tkinter as tk
from tkinter import messagebox
from menu_principal import abrir_menu_principal

def validar_login():
    usuario = entry_usuario.get()
    contrasena = entry_contrasena.get()

    if usuario == "fer" and contrasena == "12":
        messagebox.showinfo("Acceso permitido", "Inicio de sesión exitoso")
        ventana_login.destroy()
        abrir_menu_principal()
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")

ventana_login = tk.Tk()
ventana_login.title("Inicio de Sesión")
ventana_login.geometry("300x200")

tk.Label(ventana_login, text="Usuario:").pack(pady=5)
entry_usuario = tk.Entry(ventana_login)
entry_usuario.pack(pady=5)

tk.Label(ventana_login, text="Contraseña:").pack(pady=5)
entry_contrasena = tk.Entry(ventana_login, show="*")
entry_contrasena.pack(pady=5)

tk.Button(ventana_login, text="Iniciar Sesión", command=validar_login).pack(pady=10)

ventana_login.mainloop()