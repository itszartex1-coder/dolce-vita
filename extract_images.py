#!/usr/bin/env python3
"""
Extrae las imágenes embebidas de Carta 2026.pdf (fotos propias del restaurante)
y las guarda optimizadas en static/images/ para el demo web.
"""

from pathlib import Path
import pypdfium2 as pdfium
from PIL import Image

PDF = Path(r"C:\Users\Usuario\Downloads\Carta 2026.pdf")
DEST = Path(__file__).parent / "static" / "images"
DEST.mkdir(parents=True, exist_ok=True)

# Mapa: (página, índice de imagen dentro de la página) -> nombre destino
# Índices descubiertos al inspeccionar el PDF.
MAPA = {
    (1, 2): "logo-fondo",      # 1365x2048
    (2, 2): "combos",          # 1200x1600  croquetas / combos
    (3, 2): "hero-burger",     # 3600x2700  hamburguesa (hero)
    (4, 2): "pan-payes",       # 2465x3286  tosta serrano
    (5, 2): "infantil",        # 587x1264
    (6, 2): "postre",          # 1500x2000  postre pijama
    (6, 3): "helados",         # 1819x2599
}


def guardar(img: Image.Image, nombre: str, ancho_max: int = 1600, calidad: int = 86):
    img = img.convert("RGB")
    if img.width > ancho_max:
        h = round(img.height * ancho_max / img.width)
        img = img.resize((ancho_max, h), Image.LANCZOS)
    destino = DEST / f"{nombre}.jpg"
    img.save(destino, quality=calidad, optimize=True)
    print(f"OK {destino.name}  {img.size}")


def main():
    pdf = pdfium.PdfDocument(str(PDF))

    # 1) Textura de mármol: render limpio de una esquina del fondo (sin texto encima)
    #    El objeto imagen 6108x4072 es el fondo; lo tomamos del primer objeto de la pág 1.
    page1 = pdf[0]
    imgs_p1 = [o for o in page1.get_objects() if o.type == 3]
    if imgs_p1:
        marmol = imgs_p1[0].get_bitmap().to_pil()
        guardar(marmol, "marmol", ancho_max=2000, calidad=82)

    # 2) Fotos de platos según el mapa
    for (pagina, idx), nombre in MAPA.items():
        page = pdf[pagina - 1]
        imgs = [o for o in page.get_objects() if o.type == 3]
        if len(imgs) < idx:
            print(f"X  pág {pagina} img {idx}: no existe")
            continue
        try:
            pil = imgs[idx - 1].get_bitmap().to_pil()
            guardar(pil, nombre)
        except Exception as e:
            print(f"X  {nombre}: {e}")

    (DEST / "credits.txt").write_text(
        "Fotografías extraídas de 'Carta 2026.pdf', propiedad del Chiringuito Dolce Vita "
        "(Torre de la Sal). Uso exclusivo para el demo web del propio restaurante.\n",
        encoding="utf-8",
    )
    print("\nHecho.")


if __name__ == "__main__":
    main()
