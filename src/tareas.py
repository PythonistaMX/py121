"""Funciones de trabajo para los cuadernos 14 y 15 (py121).

Las funciones que se ejecutan en otros procesos deben poder importarse desde un
módulo: con el método de inicio «spawn», el proceso hijo importa este archivo
en lugar de recibir el código definido en el cuaderno.
"""
import os
import time


def calcula(n):
    """Tarea limitada por CPU: operaciones aritméticas sobre range(n)."""
    total = 0
    for i in range(n):
        total += i * i % 7
    return total


def espera(segundos):
    """Tarea limitada por E/S simulada: el proceso solo espera."""
    time.sleep(segundos)
    return segundos


def calcula_e_informa(n, cola):
    """Calcula y coloca en una cola de multiprocessing el identificador del proceso y el resultado."""
    cola.put((os.getpid(), n, calcula(n)))


def es_primo(n):
    """Indica si n es primo probando divisores impares hasta su raíz cuadrada."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def cuenta_primos(intervalo):
    """Cuenta los primos en el intervalo (inicio, fin) semiabierto."""
    inicio, fin = intervalo
    return sum(1 for n in range(inicio, fin) if es_primo(n))


def falla_si_negativo(n):
    """Regresa n al cuadrado o levanta ValueError si n es negativo."""
    if n < 0:
        raise ValueError(f"valor negativo: {n}")
    return n * n


def cuenta_primos_e_informa(intervalo, cola):
    """Cuenta los primos del intervalo y coloca (intervalo, cantidad, pid) en una cola de multiprocessing."""
    cola.put((intervalo, cuenta_primos(intervalo), os.getpid()))
