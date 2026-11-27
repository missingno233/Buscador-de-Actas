import os
import sqlite3
import unicodedata

from pypdf import PdfReader

from scraper import DB_PATH


def normalizar_texto(texto):
    if not texto:
        return ""
    sin_acentos = unicodedata.normalize("NFD", texto)
    sin_acentos = "".join(ch for ch in sin_acentos if unicodedata.category(ch) != "Mn")
    return " ".join(sin_acentos.lower().split())


def asegurar_tablas(conn):
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS documentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT, url_origen TEXT UNIQUE NOT NULL, texto_enlace TEXT NOT NULL, ruta_local TEXT NOT NULL, hash_sha256 TEXT NOT NULL, indexado INTEGER DEFAULT 0, sin_texto INTEGER DEFAULT 0
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS fragmentos ( id INTEGER PRIMARY KEY AUTOINCREMENT,documento_id INTEGER NOT NULL, pagina INTEGER NOT NULL, texto_original TEXT NOT NULL, texto_normalizado TEXT NOT NULL, FOREIGN KEY (documento_id) REFERENCES documentos (id))
        """
)
    conn.commit()


def indexar_pdfs():
    conn = sqlite3.connect(DB_PATH)
    asegurar_tablas(conn)
    cur = conn.cursor()

    cur.execute(
        """
        SELECT id, texto_enlace, ruta_local FROM documentos WHERE indexado = 0 AND sin_texto = 0 ORDER BY id ASC
        """
    )
    pendientes = cur.fetchall()

    indexados = 0
    sin_texto = 0
    errores = 0

    for doc_id, titulo, ruta_local in pendientes:
        if not ruta_local or not os.path.exists(ruta_local):
            print(f"[AVISO] No se encontró el archivo local para doc {doc_id}: {ruta_local}")
            errores += 1
            continue

        try:
            reader = PdfReader(ruta_local)
            fragmentos_doc = []

            for num_pagina, pagina in enumerate(reader.pages, start=1):
                extraido = pagina.extract_text() or ""
                limpio = " ".join(extraido.split())
                if limpio:
                    fragmentos_doc.append((doc_id, num_pagina, limpio, normalizar_texto(limpio)))

            if not fragmentos_doc:
                cur.execute("UPDATE documentos SET sin_texto = 1 WHERE id = ?", (doc_id,))
                conn.commit()
                sin_texto += 1
                print(f"[SIN TEXTO] {titulo} (pág. sin capa de texto)")
                continue

            cur.execute("DELETE FROM fragmentos WHERE documento_id = ?", (doc_id,))
            cur.executemany(
                """INSERT INTO fragmentos (documento_id, pagina, texto_original, texto_normalizado) VALUES (?, ?, ?, ?)""",
                fragmentos_doc,
            )
            cur.execute("UPDATE documentos SET indexado = 1, sin_texto = 0 WHERE id = ?", (doc_id,))
            conn.commit()
            indexados += 1
            print(f"[OK] {titulo} -> {len(fragmentos_doc)} página(s) indexada(s)")

        except Exception as exc:
            errores += 1
            print(f"[ERROR] {titulo}: {exc}")

    conn.close()
    print(f"Indexación -> Indexados: {indexados}, Sin texto: {sin_texto}, Errores: {errores}")


if __name__ == "__main__":
    indexar_pdfs()