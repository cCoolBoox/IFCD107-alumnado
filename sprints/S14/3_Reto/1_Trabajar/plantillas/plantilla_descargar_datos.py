#!/usr/bin/env python3
"""Descarga los datos del equipo en data/ y comprueba que son los del plan de datos.

Fuente: [PEGAD AQUÍ LA PÁGINA DE LA FUENTE] · Licencia: [LICENCIA] (citar a [AUTORÍA, AÑO]).
Uso, desde la raíz del repositorio:   python sprint-14/descargar_datos.py

Cómo se rellena (cuatro líneas, las marcadas con ← CAMBIAD):
  1. Ejecutadla una vez con FILAS = 0 y HUELLA = "": avisa y escribe las cifras reales.
  2. Comprobad que las filas coinciden con las que apuntasteis en el EDA.
  3. Pegad esas cifras en FILAS y HUELLA y guardadla.
  4. Pegad la misma HUELLA en el apartado de linaje de plan_datos_licencias.md.
"""
import hashlib
import urllib.request
from pathlib import Path

URL = "https://..."                      # ← CAMBIAD: enlace DIRECTO al archivo (el mismo del plan de datos)
DESTINO = Path("data/datos.csv")         # ← CAMBIAD: nombre con el que se guarda (data/ no se sube a GitHub)
FILAS = 0                                # ← CAMBIAD: filas de datos, sin contar la cabecera
HUELLA = ""                              # ← CAMBIAD: SHA-256 del archivo (se copia tras la primera ejecución)


def main():
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    print("Descargando", URL)
    with urllib.request.urlopen(URL, timeout=60) as r:
        contenido = r.read().replace(b"\r\n", b"\n")   # mismos datos con los mismos saltos de línea en Windows y Linux
    filas = contenido.count(b"\n") - 1                 # el último salto de línea cierra la última fila; la cabecera no cuenta
    huella = hashlib.sha256(contenido).hexdigest()
    print(f"Descargado: {filas} filas · huella {huella}")
    if not FILAS or not HUELLA:
        raise SystemExit("Primera ejecución: copiad las cifras de arriba en FILAS y HUELLA y volved a ejecutar.")
    if filas != FILAS or huella != HUELLA:
        raise SystemExit("Los datos no coinciden con los del plan de datos (la fuente ha cambiado). No se guardan.")
    DESTINO.write_bytes(contenido)
    print(f"Guardado {DESTINO}")


if __name__ == "__main__":
    main()
