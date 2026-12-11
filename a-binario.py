#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A binario: pasar un número a binario o a hexadecimal.

Solo tiene dos opciones:
    1 - Pasar a binario
    2 - Pasar a hexadecimal

Cómo usarla:
    python3 a-binario.py

Escribe un número entero, elige 1 o 2 y verás el resultado.
Para salir, deja el número en blanco y pulsa Intro.
Acepta números negativos y números muy grandes.
"""


def a_binario(numero):
    """Devuelve el número en binario, sin el prefijo 0b."""
    if numero < 0:
        return "-" + bin(abs(numero))[2:]
    return bin(numero)[2:]


def a_hexadecimal(numero):
    """Devuelve el número en hexadecimal (en mayúsculas), sin el prefijo 0x."""
    if numero < 0:
        return "-" + hex(abs(numero))[2:].upper()
    return hex(numero)[2:].upper()


def main():
    print("A binario: binario y hexadecimal")
    print("===================================")
    print("1 - Pasar un número a binario")
    print("2 - Pasar un número a hexadecimal")
    print()
    print("Para salir, deja el número en blanco y pulsa Intro.")
    print()

    while True:
        texto = input("Escribe un número entero: ").strip()

        if texto == "":
            print("Hasta luego.")
            break

        try:
            numero = int(texto)
        except ValueError:
            print("Eso no es un número entero. Prueba otra vez, por ejemplo: 255")
            print()
            continue

        opcion = input("Elige una opción (1 = binario, 2 = hexadecimal): ").strip()

        if opcion == "1":
            resultado = a_binario(numero)
            print(f"El número {numero} en binario es: {resultado}")
            print(f"Tiene {len(resultado.lstrip('-'))} bits.")
        elif opcion == "2":
            resultado = a_hexadecimal(numero)
            print(f"El número {numero} en hexadecimal es: {resultado}")
            print(f"Tiene {len(resultado.lstrip('-'))} dígitos.")
        else:
            print("Opción no válida. Escribe 1 o 2.")

        print()


if __name__ == "__main__":
    main()
