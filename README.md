# Biblioteca Estándar de Python (Py121)

[Python](https://www.python.org/) [Codespaces](https://github.com/features/codespaces) [License](LICENSE)

> Estado: ✅ Curso Activo | Nivel: Intermedio

Este repositorio contiene el material oficial del curso Py121, enfocado en dominar la **Biblioteca Estándar de Python** para construir aplicaciones robustas, eficientes y escalables. Es la continuación de [Py111](https://github.com/PythonistaMX/py111) y el paso previo a estructuras de datos complejas.

> **⚠️ Nota Importante:** Este repositorio se actualizó en 2026 para *Python* 3.12. Si buscas el material original, puedes encontrarlo en la rama [legacy](../../tree/legacy).

## 🗺️ Ruta de Aprendizaje

Este curso forma parte de la serie **Fundamentos de Python (py1xx)**:

| Curso | Título | Estado |
| :---: | :--- | :--- |
| **py101** | Introducción a Python 3 | Prerrequisito |
| **py111** | POO con Python 3 | Prerrequisito |
| **py121** | Biblioteca estándar de Python | ✅ **Este curso** |
| **py131** | Estructuras de Datos y Algoritmia | Siguiente paso |
| **py141** | Acceso a Datos con Python | Aplicación práctica |

Los temas de colecciones avanzadas (`collections`) se estudian en *py131*, y los de archivos CSV y JSON, bases de datos con *SQLite* y redes y *HTTP*, en *py141*.

## 🚀 Acerca del Curso

Un curso sobre la biblioteca estándar de *Python* para escribir programas robustos. Al completarlo serás capaz de:

*   **Procesar datos y texto** con iteradores, generadores, `itertools`, `functools`, formatos binarios y expresiones regulares.
*   **Interactuar con el sistema operativo**: argumentos de línea de órdenes, variables de entorno, subprocesos y sistema de archivos.
*   **Escribir código robusto** mediante gestión segura de recursos, fechas con zona horaria, registro de eventos (`logging`) y pruebas unitarias (`unittest`).
*   **Aplicar concurrencia** con hilos, procesos y ejecutores de `concurrent.futures`, sabiendo cuándo conviene cada uno.
*   **Implementar programación asíncrona** con `asyncio` y variables de contexto.

## 📅 Temario y Estructura

El contenido está dividido en cuadernos (*notebooks*) progresivos.

### Módulo 1: Datos y texto

*   `01` - [Iteradores y generadores](01_iteradores_y_generadores.ipynb)
*   `02` - [`itertools` y `functools`](02_itertools_y_functools.ipynb)
*   `03` - [`bytes` y `struct`](03_bytes_y_struct.ipynb)
*   `04` - [Expresiones regulares](04_expresiones_regulares.ipynb)

### Módulo 2: Programas y sistema

*   `05` - [Sistema y argumentos](05_sistema_y_argumentos.ipynb)
*   `06` - [Variables de entorno](06_variables_de_entorno.ipynb)
*   `07` - [Subprocesos](07_subprocesos.ipynb)
*   `08` - [`pathlib` y sistema de archivos](08_pathlib_y_sistema_de_archivos.ipynb)

### Módulo 3: Robustez

*   `09` - [Recursos y `contextlib`](09_recursos_y_contextlib.ipynb)
*   `10` - [Fechas y zonas horarias](10_fechas_y_zonas_horarias.ipynb)
*   `11` - [`logging`](11_logging.ipynb)
*   `12` - [Pruebas unitarias](12_pruebas_unitarias.ipynb)

### Módulo 4: Concurrencia

*   `13` - [Conceptos de concurrencia](13_conceptos_de_concurrencia.ipynb)
*   `14` - [Hilos y procesos](14_hilos_y_procesos.ipynb)
*   `15` - [Futuros y ejecutores](15_futuros_y_ejecutores.ipynb)

### Módulo 5: Programación asíncrona

*   `16` - [Fundamentos de `asyncio`](16_fundamentos_de_asyncio.ipynb)
*   `17` - [Gestión de tareas asíncronas](17_gestion_de_tareas_asincronas.ipynb)
*   `18` - [Sincronización asíncrona](18_sincronizacion_asincrona.ipynb)
*   `19` - [Variables de contexto y conclusiones](19_contextvars_y_conclusiones.ipynb)

### ✍️ Ejercicios y soluciones

Cada módulo tiene un cuaderno de ejercicios en [`ejercicios/`](ejercicios/) con enunciados y plantillas, y su cuaderno de soluciones en [`soluciones/`](soluciones/), donde cada solución se comprueba con `assert`:

| Módulo | Ejercicios | Soluciones |
| :--- | :--- | :--- |
| 1 | [01_ejercicios_datos_y_texto](ejercicios/01_ejercicios_datos_y_texto.ipynb) | [01_ejercicios_datos_y_texto_soluciones](soluciones/01_ejercicios_datos_y_texto_soluciones.ipynb) |
| 2 | [02_ejercicios_sistema](ejercicios/02_ejercicios_sistema.ipynb) | [02_ejercicios_sistema_soluciones](soluciones/02_ejercicios_sistema_soluciones.ipynb) |
| 3 | [03_ejercicios_robustez](ejercicios/03_ejercicios_robustez.ipynb) | [03_ejercicios_robustez_soluciones](soluciones/03_ejercicios_robustez_soluciones.ipynb) |
| 4 | [04_ejercicios_concurrencia](ejercicios/04_ejercicios_concurrencia.ipynb) | [04_ejercicios_concurrencia_soluciones](soluciones/04_ejercicios_concurrencia_soluciones.ipynb) |
| 5 | [05_ejercicios_asyncio](ejercicios/05_ejercicios_asyncio.ipynb) | [05_ejercicios_asyncio_soluciones](soluciones/05_ejercicios_asyncio_soluciones.ipynb) |

### 📁 Código de apoyo

La carpeta [`src/`](src/) contiene módulos que usan los cuadernos:

*   `estadisticas_cli.py`: programa de línea de órdenes que se construye en el cuaderno 05 y se ejecuta como subproceso en el 07.
*   `tareas.py`: funciones de trabajo para los cuadernos 14 y 15 y los ejercicios del módulo 4; deben estar en un módulo importable para poder ejecutarse en otros procesos.

## 🛠️ Instalación y Uso

¡Olvídate de configurar entornos locales complejos! Este repositorio está configurado para **GitHub Codespaces** y para [contenedores de desarrollo](https://containers.dev/) de *Visual Studio Code*. No se usa una máquina virtual.

1.  Haz clic en el botón **"Code"** (verde) arriba a la derecha.
2.  Ve a la pestaña **"Codespaces"**.
3.  Haz clic en **"Create codespace on main"**.

El entorno se iniciará automáticamente con *Python* 3.12 (según `.devcontainer/devcontainer.json`), las dependencias de `requirements.txt` y las extensiones de *Jupyter*. Abre los *notebooks* y ejecútalos en ese contenedor.

También puedes abrir el repositorio en *VS Code* y elegir **Reopen in Container**. *Jupyter* corre dentro del contenedor.

### Ejecución Local (Opcional)

Si prefieres trabajar en tu máquina:

1.  **Clonar el repositorio**
    ```bash
    git clone https://github.com/PythonistaMX/py121.git
    cd py121
    ```

2.  **Crear entorno virtual con *Python* 3.12 (Recomendado)**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    ```

3.  **Instalar dependencias**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Iniciar Jupyter**
    ```bash
    # (Asegúrate de tener jupyter instalado o instálalo con pip install jupyterlab)
    jupyter lab
    ```

## 📝 Licencia

Este material es desarrollado y mantenido por **José Luis Chiquete Valdivieso**.

Copyright © 2017-2027 Pythonista®. Este aviso aplica tanto al contenido como al código.

Este repositorio tiene **dos licencias**, según el tipo de material:

| Material | Licencia |
| :--- | :--- |
| **Contenido**: textos, explicaciones y celdas *Markdown* de los cuadernos (incluidos `ejercicios/` y `soluciones/`), este `README.md` y demás documentación | [Creative Commons Atribución 4.0 Internacional (CC-BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es) |
| **Código**: las celdas de código de los cuadernos y los archivos de [`src/`](src/) | [Licencia MIT](LICENSE) |

### Contenido: CC-BY 4.0

Eres libre de:

*   ✅ **Compartir** el material en cualquier medio o formato
*   ✅ **Adaptar**, remezclar y crear contenido derivado
*   ✅ **Usar** con fines comerciales

Con la condición de:

*   📌 **Atribución**: Debes dar crédito apropiado, proporcionar un enlace a la licencia e indicar si se han realizado cambios.

El pie de cada cuaderno indica esta licencia.

### Código: MIT

Puedes usar, copiar, modificar, fusionar, publicar, distribuir, sublicenciar y vender copias del código, con la condición de incluir el aviso de derechos de autor y el texto de la licencia en todas las copias o partes sustanciales. El código se proporciona «tal cual», sin garantía de ningún tipo. Véase el archivo [LICENSE](LICENSE) para los términos completos.

---

&copy; Pythonista®. 2017-2027.
