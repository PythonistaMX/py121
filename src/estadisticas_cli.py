"""Programa de línea de comandos del cuaderno 05 (py121), usado en el cuaderno 07.

Calcula estadísticas de una lista de números recibidos como argumentos
o, si no hay argumentos, leídos de la entrada estándar (uno por línea).

Códigos de salida: 0 éxito, 1 sin valores dentro del rango, 2 argumentos inválidos.
"""
import argparse
import sys


def crea_parser():
    parser = argparse.ArgumentParser(prog="estadisticas",
                                     description="Calcula estadísticas de una lista de números.")
    parser.add_argument("valores", nargs="*", type=float, help="números a analizar")
    parser.add_argument("--minimo", type=float, default=float("-inf"))
    parser.add_argument("--maximo", type=float, default=float("inf"))
    parser.add_argument("-v", "--verbose", action="count", default=0)
    return parser


def main(args=None):
    argumentos = crea_parser().parse_args(args)
    valores = argumentos.valores
    if not valores:
        valores = [float(linea) for linea in sys.stdin if linea.strip()]
    validos = [v for v in valores if argumentos.minimo <= v <= argumentos.maximo]
    descartados = len(valores) - len(validos)
    if descartados and argumentos.verbose:
        print(f"aviso: valores descartados por estar fuera de rango: {descartados}", file=sys.stderr)
    if not validos:
        print("error: no hay valores dentro del rango", file=sys.stderr)
        return 1
    print(f"cantidad={len(validos)} minimo={min(validos)} maximo={max(validos)} "
          f"promedio={sum(validos) / len(validos):.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
