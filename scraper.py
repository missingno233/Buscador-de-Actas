import hashlib
import json
import os
import re
import sqlite3
import time
from collections import deque
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
PDF_DIR = os.path.join(DATA_DIR, "pdfs")
URLS_FILE = os.path.join(DATA_DIR, "urls.json")
DB_PATH = os.path.join(DATA_DIR, "actas.db")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) BuscadorActas/1.0"
}
RUTAS_IGNORAR = ("/contacto", "/login", "/wp-login", "/feed", "/calendar")
PALABRAS_CLAVE = ("acta", "sesi", "acuerdo")


def es_relevante(url, texto):
    contenido = (url + " " + (texto or "")).lower()
    return any(p in contenido for p in PALABRAS_CLAVE)


def init_db():
    os.makedirs(PDF_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS documentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT, url_origen TEXT UNIQUE NOT NULL, texto_enlace TEXT NOT NULL, ruta_local TEXT NOT NULL, hash_sha256 TEXT NOT NULL, indexado INTEGER DEFAULT 0, sin_texto INTEGER DEFAULT 0
        )
        """
    )
    conn.commit()
    return conn


def cargar_urls():
    if not os.path.exists(URLS_FILE):
        return []
    with open(URLS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [u.strip() for u in data.get("seed_urls", []) if u.strip()]


def agregar_url(nueva_url):
    nueva_url = nueva_url.strip()
    if not nueva_url:
        return False
    urls = cargar_urls()
    if nueva_url not in urls:
        urls.append(nueva_url)
        with open(URLS_FILE, "w", encoding="utf-8") as f:
            json.dump({"seed_urls": urls}, f, indent=2, ensure_ascii=False)
    return True


def slug_seguro(texto):
    limpio = re.sub(r"[^a-zA-Z0-9_-]+", "_", texto.strip())
    return (limpio[:50] or "acta").strip("_")


def ya_registrado(conn, url_pdf):
    cur = conn.cursor()
    cur.execute("SELECT ruta_local FROM documentos WHERE url_origen = ?", (url_pdf,))
    row = cur.fetchone()
    if row and os.path.exists(row[0]):
        return True
    return False


def es_url_pdf(url, headers):
    if urlparse(url).path.lower().endswith(".pdf"):
        return True
    content_type = headers.get("Content-Type", "").lower()
    return "application/pdf" in content_type


def descargar_pdf(conn, url_pdf, texto_enlace, timeout=8):
    if ya_registrado(conn, url_pdf):
        return "omitido"

    try:
        resp = requests.get(url_pdf, headers=HEADERS, timeout=timeout, stream=True)
        resp.raise_for_status()
        if not es_url_pdf(url_pdf, resp.headers):
            return "no_pdf"

        contenido = resp.content
        if not contenido:
            return "vacio"

        hash_doc = hashlib.sha256(contenido).hexdigest()
        nombre_archivo = f"{slug_seguro(texto_enlace)}_{hash_doc[:10]}.pdf"
        ruta_local = os.path.join(PDF_DIR, nombre_archivo)

        with open(ruta_local, "wb") as f:
            f.write(contenido)

        cur = conn.cursor()
        cur.execute(
            """
            INSERT OR IGNORE INTO documentos (url_origen, texto_enlace, ruta_local, hash_sha256, indexado, sin_texto) VALUES (?, ?, ?, ?, 0, 0)
            """,
            (url_pdf, texto_enlace.strip() or nombre_archivo, ruta_local, hash_doc),
        )
        conn.commit()
        return "descargado"
    except requests.RequestException as exc:
        print(f"[AVISO] Error al descargar {url_pdf}: {exc}")
        return "error"


def raspar_actas(max_profundidad=2, max_paginas=40, pausa=0.5, timeout=6):
    conn = init_db()
    semillas = cargar_urls()
    if not semillas:
        print("[AVISO] No hay URLs en data/urls.json")
        conn.close()
        return

    dominios_permitidos = {urlparse(u).netloc for u in semillas if urlparse(u).netloc}
    visitadas = set()
    cola = deque((u, 0) for u in semillas)
    paginas_revisadas = 0
    resumen = {"descargados": 0, "omitidos": 0, "errores": 0}

    while cola and paginas_revisadas < max_paginas:
        url_actual, prof = cola.popleft()
        if url_actual in visitadas or prof > max_profundidad:
            continue
        if any(r in urlparse(url_actual).path.lower() for r in RUTAS_IGNORAR):
            visitadas.add(url_actual)
            continue
        visitadas.add(url_actual)

        try:
            resp = requests.get(url_actual, headers=HEADERS, timeout=timeout)
            resp.raise_for_status()
        except requests.RequestException as exc:
            print(f"[AVISO] No se pudo abrir {url_actual}: {exc}")
            resumen["errores"] += 1
            continue

        paginas_revisadas += 1
        time.sleep(pausa)

        if es_url_pdf(url_actual, resp.headers):
            estado = descargar_pdf(conn, url_actual, os.path.basename(urlparse(url_actual).path), timeout=timeout + 2)
            if estado == "descargado":
                resumen["descargados"] += 1
            elif estado == "omitido":
                resumen["omitidos"] += 1
            elif estado == "error":
                resumen["errores"] += 1
            continue

        if "text/html" not in resp.headers.get("Content-Type", "").lower():
            continue

        soup = BeautifulSoup(resp.text, "html.parser")
        for tag_a in soup.find_all("a", href=True):
            href = tag_a["href"].strip()
            if href.startswith(("mailto:", "javascript:", "#")):
                continue

            abs_url = urljoin(url_actual, href).split("#")[0]
            parsed = urlparse(abs_url)
            if parsed.scheme not in ("http", "https"):
                continue
            if parsed.netloc not in dominios_permitidos:
                continue
            if any(r in parsed.path.lower() for r in RUTAS_IGNORAR):
                continue

            texto_a = " ".join(tag_a.get_text(" ", strip=True).split())
            if not es_relevante(abs_url, texto_a):
                continue
            if parsed.path.lower().endswith(".pdf"):
                estado = descargar_pdf(conn, abs_url, texto_a or os.path.basename(parsed.path), timeout=timeout + 2)
                if estado == "descargado":
                    resumen["descargados"] += 1
                elif estado == "omitido":
                    resumen["omitidos"] += 1
                elif estado == "error":
                    resumen["errores"] += 1
                continue

            if prof < max_profundidad and abs_url not in visitadas:
                cola.append((abs_url, prof + 1))

    conn.close()
    print(f"Resumen -> Descargados: {resumen['descargados']}, Omitidos: {resumen['omitidos']}, Errores: {resumen['errores']}")


if __name__ == "__main__":
    raspar_actas()