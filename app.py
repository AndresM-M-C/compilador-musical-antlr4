import base64
import glob
import os
import shutil
import subprocess
import tempfile

from flask import Flask, jsonify, request, send_from_directory

from bazilio.lenguaje import ejecutar
from bazilio.musica import a_lilypond, a_midi

AQUI = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    static_folder=os.path.join(AQUI, "static"),
    static_url_path="/static",
)


@app.get("/")
def inicio():
    """Sirve la interfaz web principal de composición musical."""
    return send_from_directory(app.static_folder, "index.html")


@app.get("/salud")
def salud():
    """Endpoint de verificación de vida del servidor."""
    return jsonify({"estado": "ok", "version": "1.0"})


@app.get("/api/ejemplos")
def ejemplos():
    """Devuelve la lista ordenada de ejemplos .bzl disponibles."""
    lista = []
    for ruta in sorted(glob.glob(os.path.join(AQUI, "ejemplos", "*.bzl"))):
        with open(ruta, encoding="utf-8") as f:
            lista.append(
                {
                    "nombre": os.path.splitext(os.path.basename(ruta))[0],
                    "codigo": f.read(),
                }
            )
    return jsonify(lista)


@app.post("/api/ejecutar")
def api_ejecutar():
    """Ejecuta código Bazilio y devuelve notas por canal, salida, LilyPond y MIDI."""
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict) or not isinstance(datos.get("codigo"), str):
        return jsonify({"ok": False, "error": "Envía un JSON con el campo «codigo»."}), 400

    entrada = datos.get("entrada", "")
    if not isinstance(entrada, str):
        entrada = ""

    resultado = ejecutar(datos["codigo"], entrada=entrada)
    canales = resultado.get("canales") or []
    resultado["lilypond"] = a_lilypond(resultado) if canales else ""
    resultado["midi_b64"] = (
        base64.b64encode(a_midi(resultado)).decode("ascii") if canales else ""
    )
    return jsonify(resultado)


@app.post("/api/partitura")
def api_partitura():
    """Compila código LilyPond a PDF e imágenes PNG en base64 si LilyPond está disponible."""
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict) or not isinstance(datos.get("lilypond"), str):
        return jsonify({"ok": False, "error": "Envía un JSON con el campo «lilypond»."}), 400

    contenido_ly = datos["lilypond"].strip()
    if not contenido_ly:
        return jsonify({"ok": False, "disponible": True, "paginas_png": [], "pdf_b64": ""})

    if shutil.which("lilypond") is None:
        return jsonify({
            "ok": False,
            "disponible": False,
            "error": "LilyPond no está instalado en el servidor.",
            "paginas_png": [],
            "pdf_b64": "",
        })

    with tempfile.TemporaryDirectory() as tmpdir:
        ruta_ly = os.path.join(tmpdir, "partitura.ly")
        ruta_pdf = os.path.join(tmpdir, "partitura.pdf")
        with open(ruta_ly, "w", encoding="utf-8", newline="\n") as f:
            f.write(contenido_ly + "\n")

        res = subprocess.run(
            ["lilypond", "-o", "partitura", "partitura.ly"],
            cwd=tmpdir,
            capture_output=True,
            text=True,
            timeout=20,
        )
        if res.returncode != 0 or not os.path.exists(ruta_pdf):
            return jsonify({
                "ok": False,
                "disponible": True,
                "error": res.stderr.strip() or "No se pudo compilar la partitura con LilyPond.",
                "paginas_png": [],
                "pdf_b64": "",
            })

        with open(ruta_pdf, "rb") as f:
            pdf_b64 = base64.b64encode(f.read()).decode("ascii")

        paginas_png = []
        if shutil.which("pdftoppm") is not None:
            prefijo = os.path.join(tmpdir, "pagina")
            r_png = subprocess.run(
                ["pdftoppm", "-png", "-r", "180", ruta_pdf, prefijo],
                cwd=tmpdir,
                capture_output=True,
                text=True,
                timeout=20,
            )
            if r_png.returncode == 0:
                for ruta_img in sorted(glob.glob(prefijo + "-*.png")):
                    with open(ruta_img, "rb") as img_f:
                        b64 = base64.b64encode(img_f.read()).decode("ascii")
                        paginas_png.append(f"data:image/png;base64,{b64}")

        return jsonify({
            "ok": True,
            "disponible": True,
            "paginas_png": paginas_png,
            "pdf_b64": pdf_b64,
        })


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
