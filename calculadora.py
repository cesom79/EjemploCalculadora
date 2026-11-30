# Calculadora sencilla de dos numeros.
# Operaciones básicas: suma, resta, multiplicación y division.

import tkinter as tk


def calcular():
    try:
        # get() lee lo que se escribe en los cuadros de la interfaz.
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())

        if opcion.get() == "1":
            resultado = num1 + num2
        elif opcion.get() == "2":
            resultado = num1 - num2
        elif opcion.get() == "3":
            resultado = num1 * num2
        elif opcion.get() == "4":
            resultado = num1 / num2
        else:
            etiqueta_resultado.config(text="Opcion no valida")
            return  # Termina la función

        etiqueta_resultado.config(text=f"Resultado {resultado:.2f}")

    # Si se escribe en letras o queda vacío
    except ValueError:
        etiqueta_resultado.config(text="Escribe solo numeros")
    # Si se divide entre 0
    except ZeroDivisionError:
        etiqueta_resultado.config(text="No se puede dividir entre cero")


# Ventana principal (fuera de la función calcular)
ventana = tk.Tk()
ventana.title("Calculadora")

# Etiquetas y cuadros de texto
tk.Label(ventana, text="Primer número:").pack()
entrada1 = tk.Entry(ventana)
entrada1.pack()

tk.Label(ventana, text="Segundo número:").pack()
entrada2 = tk.Entry(ventana)
entrada2.pack()

# Menú de operaciones
opcion = tk.StringVar()
tk.Radiobutton(ventana, text="1. sumar", variable=opcion, value="1").pack()
tk.Radiobutton(ventana, text="2. restar", variable=opcion, value="2").pack()
tk.Radiobutton(ventana, text="3. multiplicar", variable=opcion, value="3").pack()
tk.Radiobutton(ventana, text="4. dividir", variable=opcion, value="4").pack()

# Botón (se usa 'command', no 'comand')
tk.Button(ventana, text="Calcular", command=calcular).pack()

# Etiqueta del resultado
etiqueta_resultado = tk.Label(ventana, text="Resultado:")
etiqueta_resultado.pack()

ventana.mainloop()