import os

from flask import Flask, render_template, request, send_from_directory

from scraper import PDF_DIR, agregar_url, cargar_urls, raspar_actas
from search import buscar_actas

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    consulta = request.args.get("q", "").strip()
    umbral = float(request.args.get("umbral", "0.65") or "0.65")
    resultados = buscar_actas(consulta, umbral_difuso=umbral) if consulta else []
    urls_semilla = cargar_urls()

    mensaje = request.args.get("msg", "")
    if "q" in request.args  and not consulta:
        mensaje = "Escribe algo para buscar"

    return render_template(
        "index.html",
        consulta=consulta,
        umbral=umbral,
        resultados=resultados,
        urls_semilla=urls_semilla,
        mensaje = mensaje,
    )


@app.route("/urls", methods=["POST"])
def gestionar_urls():
    nueva_url = request.form.get("nueva_url", "").strip()
    if nueva_url:
        agregar_url(nueva_url)
        return render_template(
            "index.html",
            consulta="",
            umbral=0.65,
            resultados=[],
            urls_semilla=cargar_urls(),
            mensaje=f"URL agregada a data/urls.json: {nueva_url}",
        )
    return render_template(
        "index.html",
        consulta="",
        umbral=0.65,
        resultados=[],
        urls_semilla=cargar_urls(),
        mensaje="Escribe una URL válida antes de guardar.",
    )


@app.route("/raspar", methods=["POST"])
def ejecutar_raspado():
    raspar_actas()
    return render_template(
        "index.html",
        consulta="",
        umbral=0.65,
        resultados=[],
        urls_semilla=cargar_urls(),
        mensaje="Proceso de raspado finalizado. Ejecuta indexer.py para actualizar el índice.",
    )


@app.route("/pdf/<path:nombre_archivo>", methods=["GET"])
def ver_pdf(nombre_archivo):
    ruta_segura = os.path.basename(nombre_archivo)
    return send_from_directory(PDF_DIR, ruta_segura)


if __name__ == "__main__":
    app.run(debug=True, port=5000)