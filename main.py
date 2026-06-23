from funciones.matematicas import *
from funciones.utilidades import *


def mostrar_menu():
    print("\n========================")
    print(" MENÚ PRINCIPAL")
    print("========================")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Verificar número par")
    print("6. Encontrar número mayor")
    print("7. Salir")


while True:

    mostrar_menu()

    opcion = input("Seleccione una opción: ")

    if opcion == "7":
        print("Programa finalizado.")
        break

    elif opcion == "1":

        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))

        print("Resultado:", sumar(a, b))

    elif opcion == "2":

        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))

        print("Resultado:", restar(a, b))

    elif opcion == "3":

        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))

        print("Resultado:", multiplicar(a, b))

    elif opcion == "4":

        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))

        print("Resultado:", dividir(a, b))

    elif opcion == "5":

        numero = int(input("Ingrese un número: "))

        if es_par(numero):
            print("El número es PAR")
        else:
            print("El número es IMPAR")

    elif opcion == "6":

        a = float(input("Ingrese el primer número: "))
        b = float(input("Ingrese el segundo número: "))

        print("El mayor es:", mayor(a, b))

    else:
        print("Opción inválida.")