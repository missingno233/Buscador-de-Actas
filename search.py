import sqlite3
import unicodedata
import re

from indexer import asegurar_tablas

from Levenshtein import ratio

from scraper import DB_PATH


def normalizar(texto):
    sin_acentos = unicodedata.normalize("NFD", texto or "")
    sin_acentos = "".join(ch for ch in sin_acentos if unicodedata.category(ch) != "Mn")
    return " ".join(sin_acentos.lower().split())


def crear_fragmento_resumen(texto_orig, consulta, ancho=180):
    limpio = " ".join((texto_orig or "").split())
    if len(limpio) <= ancho:
        return limpio
    pos = normalizar(limpio).find(normalizar(consulta))
    if pos == -1:
        return limpio[:ancho].rstrip() + "..."
    inicio = max(0, pos - ancho // 3)
    fin = min(len(limpio), inicio + ancho)
    prefijo = "..." if inicio > 0 else ""
    sufijo = "..." if fin < len(limpio) else ""
    return f"{prefijo}{limpio[inicio:fin].strip()}{sufijo}"


def buscar_actas(consulta, umbral_difuso=0.65, limite=25):
    q_norm = normalizar(consulta)
    if not q_norm:
        return []

    conn = sqlite3.connect(DB_PATH)
    asegurar_tablas(conn)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute(
        """
        SELECT
            f.id AS fragmento_id, f.documento_id, f.pagina, f.texto_original, f.texto_normalizado, d.texto_enlace AS titulo, d.url_origen, d.ruta_local FROM fragmentos f INNER JOIN documentos d ON d.id = f.documento_id
        """
    )
    filas = cur.fetchall()
    conn.close()

    palabras_q = q_norm.split()
    resultados = []

    for fila in filas:
        texto_norm = fila["texto_normalizado"] or ""
        if not texto_norm:
            continue

        if re.search(r"\b" + re.escape(q_norm)+ "r\b", texto_norm):
        if re.search(r"\b" + re.escape(q_norm)+ r"\b", texto_norm):
            puntaje = 1.0
        elif q_norm in texto_norm:
            puntaje = 0.8
        else:
            tokens = texto_norm.split()
            if not tokens:
                continue
            ventana = max(1, len(palabras_q))
            mejor_vent = 0.0
            for i in range(len(tokens)):
                candidato = " ".join(tokens[i : i + ventana])
                sim = ratio(q_norm, candidato)
                if sim > mejor_vent:
                    mejor_vent = sim
            mejor_token = max(ratio(q_norm, tok) for tok in tokens)
            puntaje = max(mejor_vent, mejor_token * 0.92)

        if puntaje >= umbral_difuso:
            resultados.append(
                {
                    "documento_id": fila["documento_id"],
                    "titulo": fila["titulo"],
                    "url_origen": fila["url_origen"],
                    "pagina": fila["pagina"],
                    "puntaje": round(puntaje * 100, 1),
                    "extracto": crear_fragmento_resumen(fila["texto_original"], consulta),
                }
            )

    resultados.sort(key=lambda item: (-item["puntaje"], item["titulo"], item["pagina"]))
    return resultados[:limite]


if __name__ == "__main__":
    muestra = buscar_actas("informe")
    print(f"Coincidencias encontradas: {len(muestra)}")
    for r in muestra[:5]:
        print(f"- [{r['puntaje']}%] {r['titulo']} (pág. {r['pagina']}): {r['extracto']}")