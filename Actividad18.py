import tkinter as tk

ventana = tk.Tk()
ventana.title("Mi primera Interfaz")
ventana.geometry("500x400")

etiqueta1 = tk.Label(ventana, text="Ingresa el primer numero:")
etiqueta1.pack(pady=5)
entrada1 = tk.Entry(ventana)
entrada1.pack(pady=5)

etiqueta2 = tk.Label(ventana, text="Ingrese el segundo numero: ")
etiqueta2.pack(pady=5)
entrada2 = tk.Entry(ventana)
entrada2.pack(pady=5)

etiqueta_suma = tk.Label(ventana, text="la suma es: ")
etiqueta_suma.pack(pady=10)

def sumar():
        numero1 = float(entrada1.get())
        numero2 = float(entrada2.get())
        valores = numero1 + numero2
        etiqueta_suma.config(text=f"La suma es: {valores}")

def limpiar():
    entrada2.delete(0, tk.END)
    etiqueta2.config(text="Escribe tu nombre:")

#boton_saludar = tk.Button(ventana, text="Saludar", command=saludar)
#boton_saludar.pack(pady=5)
boton_Suma = tk.Button(ventana, text="Suma", command=sumar)
boton_Suma.pack(pady=5)
boton_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
boton_limpiar.pack(pady=5)

boton_salir = tk.Button(ventana, text="Salir", command=ventana.quit)
boton_salir.pack(pady=5)

ventana.mainloop()