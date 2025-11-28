import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

def abrir_ventana_productos(ventana_principal):
    ventana_productos = tk.Toplevel(ventana_principal)
    ventana_productos.title("Catálogo de Camionetas")
    ventana_productos.geometry("1000x1000")
    ventana_productos.configure(bg="white")

    tk.Label(ventana_productos, text="Catálogo de Camionetas", font=("Arial", 22, "bold"), bg="white").pack(pady=15)

    frame_botones = tk.Frame(ventana_productos, bg="white")
    frame_botones.pack(expand=True)


    imagen1 = Image.open("urus.jpg").resize((100, 100))
    img1 = ImageTk.PhotoImage(imagen1)

    imagen2 = Image.open("trx.jpg").resize((100, 100))
    img2 = ImageTk.PhotoImage(imagen2)

    imagen3 = Image.open("amg.jpg").resize((100, 100))
    img3 = ImageTk.PhotoImage(imagen3)

    imagen4 = Image.open("cupra.jpg").resize((100, 100))
    img4 = ImageTk.PhotoImage(imagen4)

    imagen5 = Image.open("ct6.jpg").resize((100, 100))
    img5 = ImageTk.PhotoImage(imagen5)

    imagen6 = Image.open("nautilus.jpg").resize((100, 100))
    img6 = ImageTk.PhotoImage(imagen6)

    def info_urus():
        messagebox.showinfo("Carro 1", "Lamborghini Urus\nPrecio aprox: $6,000,000 MXN")

    def info_trx():
        messagebox.showinfo("Carro 2", "RAM 1500 TRX\nPrecio aprox: $2,700,000 MXN")

    def info_amg():
        messagebox.showinfo("Carro 3", "Mercedes-AMG G63\nPrecio aprox: $3,000,000 MXN")

    def info_cupra():
        messagebox.showinfo("Carro4", "Cupra Formentor\nPrecio aprox: $800,000 MXN")

    def info_ct6():
        messagebox.showinfo("Carro5", "Cadillac CT6\nPrecio aprox: $325,000 MXN")

    def info_nautilus():
        messagebox.showinfo("Carro6", "Lincoln Nautilus\nPrecio aprox: $1,500,000 MXN")

    btn1 = tk.Button(frame_botones, text="Lamborghini Urus", image=img1, compound="top",
                     font=("Arial", 15, "bold"), command=info_urus)
    btn2 = tk.Button(frame_botones, text="RAM 1500 TRX", image=img2, compound="top",
                     font=("Arial", 15, "bold"), command=info_trx)
    btn3 = tk.Button(frame_botones, text="Mercedes-AMG G63", image=img3, compound="top",
                     font=("Arial", 15, "bold"), command=info_amg)
    btn4 = tk.Button(frame_botones, text="Cupra Formentor", image=img4, compound="top",
                     font=("Arial", 15, "bold"), command=info_cupra)
    btn5 = tk.Button(frame_botones, text="Cadillac CT6", image=img5, compound="top",
                     font=("Arial", 15, "bold"), command=info_ct6)
    btn6 = tk.Button(frame_botones, text="Lincoln Nautilus", image=img6, compound="top",
                     font=("Arial", 15, "bold"), command=info_nautilus)

    btn1.grid(row=0, column=0, padx=30, pady=20)
    btn2.grid(row=0, column=1, padx=30, pady=20)
    btn3.grid(row=1, column=0, padx=30, pady=20)
    btn4.grid(row=1, column=1, padx=30, pady=20)
    btn5.grid(row=0, column=2, padx=30, pady=20)
    btn6.grid(row=1, column=2, padx=30, pady=20)

    # Mantener referencias de imágenes
    ventana_productos.img1 = img1
    ventana_productos.img2 = img2
    ventana_productos.img3 = img3
    ventana_productos.img4 = img4
    ventana_productos.img5 = img5
    ventana_productos.img6 = img6

    tk.Button(ventana_productos, text="Salir", width=25, command=ventana_productos.destroy).pack(expand=True)

    ventana_productos.mainloop()

