#!/usr/bin/env python3
"""Comprobaciones estáticas de los cuadernos, sin ejecutarlos.

Valida la estructura (nbformat), que no haya salidas guardadas, que el
pie incluya 2017-2027 y que, en los cuadernos principales y en
soluciones/, cada celda de código esté precedida por una celda Markdown
que empieza con «La siguiente celda» o «Las siguientes celdas».
Los enunciados de ejercicios/ solo se validan en estructura y sintaxis;
se admite el marcador ... de las plantillas y no se ejecutan.
"""

from __future__ import annotations

import ast
import glob
import os
import re
import sys

import nbformat

INTRO = re.compile(
    r"^[\s*>\-]*(La siguiente celda|Las siguientes celdas)"
)
PIE = "2017-2027"
COMANDOS_INSTALACION = {"pip", "pip3", "conda"}


def fuente(cell) -> str:
    src = cell.source
    if isinstance(src, list):
        return "".join(src)
    return src or ""


def listar(patrones: list[str]) -> list[str]:
    rutas: list[str] = []
    for patron in patrones:
        rutas += sorted(glob.glob(patron))
    return [p for p in rutas if "Copy" not in os.path.basename(p)]


def principales() -> list[str]:
    return listar(
        [
            "[0-9][0-9]_*.ipynb",
            os.path.join("soluciones", "[0-9][0-9]_*_soluciones.ipynb"),
        ]
    )


def enunciados() -> list[str]:
    return listar([os.path.join("ejercicios", "[0-9][0-9]_*.ipynb")])


def todos() -> list[str]:
    return principales() + enunciados()


def fuente_para_compilar(fuente_celda: str) -> str:
    lineas = []
    for linea in fuente_celda.splitlines():
        texto = linea.lstrip()
        if texto.startswith(("%", "!")):
            continue
        primer = texto.split(None, 1)[0] if texto.strip() else ""
        if primer in COMANDOS_INSTALACION:
            continue
        lineas.append(linea)
    return "\n".join(lineas)


def empieza_con_cell_magic(texto: str) -> bool:
    for linea in texto.splitlines():
        if linea.strip():
            return linea.lstrip().startswith("%%")
    return False


def comprobar_salidas(path: str, nb) -> list[str]:
    fallas: list[str] = []
    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        salidas = cell.get("outputs") or []
        if salidas:
            fallas.append(f"{path} celda {i}: tiene salidas guardadas")
        if cell.get("execution_count") is not None:
            fallas.append(f"{path} celda {i}: tiene execution_count")
    return fallas


def comprobar_pie(path: str, nb) -> list[str]:
    textos = [fuente(c) for c in nb.cells]
    if any(PIE in t for t in textos):
        return []
    return [f"{path}: falta el pie {PIE}"]


def comprobar_introduccion(path: str, nb) -> list[str]:
    fallas: list[str] = []
    cells = nb.cells
    for i, cell in enumerate(cells):
        if cell.cell_type != "code":
            continue
        previa = cells[i - 1] if i else None
        texto = fuente(previa).lstrip("\n") if previa is not None else ""
        if (
            previa is not None
            and previa.cell_type == "markdown"
            and INTRO.search(texto)
        ):
            continue
        fallas.append(
            f"{path} celda {i}: no la precede una introducción "
            "«La siguiente celda…»"
        )
    return fallas


def comprobar_sintaxis(path: str, nb) -> list[str]:
    fallas: list[str] = []
    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        texto = fuente(cell)
        if empieza_con_cell_magic(texto):
            continue
        texto = fuente_para_compilar(texto)
        if not texto.strip():
            continue
        try:
            compile(
                texto,
                f"{path}[{i}]",
                "exec",
                flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT | ast.PyCF_ONLY_AST,
            )
        except SyntaxError as exc:
            fallas.append(f"{path} celda {i}: {exc.msg} (línea {exc.lineno})")
    return fallas


def main() -> int:
    rutas = todos()
    if not rutas:
        print("[VALIDACIÓN] No se encontraron notebooks.", file=sys.stderr)
        return 1

    fallas: list[str] = []
    lecciones = set(principales())
    for path in rutas:
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        fallas.extend(comprobar_salidas(path, nb))
        fallas.extend(comprobar_pie(path, nb))
        if path in lecciones:
            fallas.extend(comprobar_introduccion(path, nb))
        else:
            fallas.extend(comprobar_sintaxis(path, nb))
        print(f"[OK] {path}")

    if fallas:
        print("\n[VALIDACIÓN] Fallaron:", *fallas, sep="\n  - ")
        return 1
    print(
        f"[VALIDACIÓN] Comprobaciones estáticas correctas "
        f"en {len(rutas)} cuadernos."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
