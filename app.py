#!/usr/bin/env python3
"""
Chiringuito Dolce Vita — Torre de la Sal
Demo web (Flask). Datos y fotos reales del restaurante.
"""

import os
import json
from pathlib import Path
from flask import Flask, render_template

app = Flask(__name__)

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

# Datos reales del negocio (para usar en plantillas)
NEGOCIO = {
    "nombre": "Dolce Vita",
    "subtitulo": "Chiringuito · Torre de la Sal",
    "telefono_pretty": "645 31 77 73",
    "telefono": "+34645317773",
    "direccion": "Playa de Torre de la Sal, Cabanes (Castellón)",
    "horario": "Viernes a domingo · 12:00 – 21:00",
    "rating": "4,4",
    "resenas": "426",
    "instagram": "https://www.instagram.com/chiringuitodolcevita/",
    "facebook": "https://www.facebook.com/chiringuitodolcevitatorredelasal/",
    "maps": "https://maps.app.goo.gl/5sU8jH9e84vs2X1v6",
}


def load_carta():
    path = DATA_DIR / "carta.json"
    if path.exists():
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return []


@app.context_processor
def inject_negocio():
    return {"negocio": NEGOCIO}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/carta")
def carta():
    secciones = load_carta()
    return render_template("carta.html", secciones=secciones)


@app.route("/contacto")
def contacto():
    return render_template("contacto.html")


@app.errorhandler(404)
def notfound(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    port = int(os.environ.get("PORT", 5006))
    app.run(host="0.0.0.0", port=port, debug=debug)
