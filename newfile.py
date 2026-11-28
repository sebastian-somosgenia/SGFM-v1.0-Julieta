import os
import re

# Cambiá a True cuando el listado de la primera corrida esté bien
APLICAR = False

RAIZ = os.path.dirname(os.path.abspath(__file__))
CARPETAS = ["assets", "casos-de-estudio"]
EXT_IMG = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".heic", ".tif", ".tiff"}


def clave_natural(texto):
    return [int(p) if p.isdigit() else p.lower() for p in re.split(r"(\d+)", texto)]


def procesar(carpeta):
    nombre = os.path.basename(carpeta)
    patron = re.compile("^" + re.escape(nombre) + r"-(\d+)")

    archivos = [
        f for f in os.listdir(carpeta)
        if os.path.isfile(os.path.join(carpeta, f))
        and os.path.splitext(f)[1].lower() in EXT_IMG
    ]

    max_n = 0
    pendientes = []
    for f in archivos:
        m = patron.match(f)
        if m:
            max_n = max(max_n, int(m.group(1)))
        elif not f.startswith(nombre):
            pendientes.append(f)

    pendientes.sort(key=clave_natural)

    for f in pendientes:
        max_n += 1
        ext = os.path.splitext(f)[1]
        nuevo = f"{nombre}-{max_n:03d}{ext}"
        origen = os.path.join(carpeta, f)
        destino = os.path.join(carpeta, nuevo)
        print(f"{origen}  ->  {nuevo}")
        if APLICAR:
            os.rename(origen, destino)


def main():
    for raiz_carpeta in CARPETAS:
        base = os.path.join(RAIZ, raiz_carpeta)
        if not os.path.isdir(base):
            print(f"No encontré: {base}")
            continue
        for dirpath, _dirnames, _filenames in os.walk(base):
            procesar(dirpath)

    print("\nModo:", "APLICADO" if APLICAR else "solo vista previa (no se renombró nada)")


if __name__ == "__main__":
    main()