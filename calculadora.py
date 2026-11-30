#Calculadora sencilla de dos numeros.
#Operaciones básicas: suma, resta, multiplicación y division.

import tkinter as tk

def calcular():
    try:
        #get() lee lo que se escribe en los cuadros de la interfaz. Regresa el texto o su respectiva conversion
        num1=float(entrada1.get())
        num2=float(entrada2.get())

        if opcion.get()== "1":
            resultado = num1 + num2
        elif opcion.get()=="2":
            resultado = num1 - num2
        elif opcion.get()=="3":
            resultado=num1 * num2
        elif opcion.get()=="4":
            resultado=num1 / num2
        else:
            etiqueta_resultado.config(text="Opcion no valida")
            return #Termina la Funcion

        etiqueta_resultado.config(text= f"Resultado {resultado:.2f}") #:.(numero)f - Puede tener hasta dos decimales

    #Si se escribe en letras                 
    except ValueError:
        etiqueta_resultado.config(text="Escribe solo numeros")
    #Si se divide entre 0
    except ZeroDivisionError:
        etiqueta_resultado.config(text="No se puede dividir entre cero")

    #Ventana principal
    ventana=tk.Tk()
    ventana.title("Calculadora")

    #Etiquetas y cuadros de texto
    tk.Label(ventana, text="Primer número:").pack()
    entrada1=tk.Entry()
    entrada1.pack()

    tk.Label(ventana, text="Segundo número:").pack()
    entrada2=tk.Entry()
    entrada2.pack()

    #Menú de operaciones
    #Los cuatro usan las mismas variables(opcion) por eso solo se marca uno
    #Al marcar uno "Opcio" toma su value
    opcion=tk.StringVar()
    tk.Radiobutton(ventana, text="1. sumar", variable=opcion, value="1").pack()
    tk.Radiobutton(ventana, text="2. restar", variable=opcion, value="2").pack()
    tk.Radiobutton(ventana, text="3. multiplicar", variable=opcion, value="3").pack()
    tk.Radiobutton(ventana, text="4. dividir", variable=opcion, value="4").pack()

    #Boton, command recibe el nombre de la función sin parentesis
    tk.Button(ventana, text="Calcular", comand=calcular).pack()

    #Etiqueta del resultado
    etiqueta_resultado = tk.Label(ventana, text="Resultado:")
    etiqueta_resultado.pack()

    #
    ventana.mainloop()
