import base64
import glob
import os
import re
import shutil
import subprocess
import tempfile

from flask import Flask, jsonify, make_response, request, send_from_directory

from bazilio.lenguaje import ejecutar
from bazilio.musica import a_lilypond, a_midi

AQUI = os.path.dirname(os.path.abspath(__file__))
CARPETA_STATIC = os.path.join(AQUI, "static")

app = Flask(
    __name__,
    static_folder=CARPETA_STATIC,
    static_url_path="/static",
)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024  # 1 MB máximo por petición


def _envolver_codigo_si_hace_falta(codigo: str) -> str:
    """
    Si el usuario escribe notas sueltas o sentencias sin bloque Main |: ... :|,
    las envuelve en un bloque Main válido para Bazilio preservando comillas
    y sentencias con canal/clave/instrumento.
    Si ya contiene '|:', se deja intacto.
    """
    crudo = (codigo or "").strip()
    if not crudo:
        return ""
    if "|:" in crudo:
        return crudo

    tiene_instruccion = bool(
        re.search(
            r"(?:^|\s)(?:instrumento|tempo|canal|clave|silencio)\b|<-|<<|8<|<w>|\(\s*:\s*\)|\b[A-Z][A-Za-z0-9_]*\s*\(",
            crudo,
            re.MULTILINE,
        )
    )
    if not tiene_instruccion:
        return f"Main |:\n    (:) {{ {crudo} }}\n:|"

    lineas = []
    for raw_line in crudo.splitlines():
        t = raw_line.strip()
        if not t:
            continue
        if (
            t.startswith("#")
            or re.match(r"^(?:instrumento|tempo|canal|clave|silencio)\b", t)
            or "<-" in t
            or "<<" in t
            or "8<" in t
            or "<w>" in t
            or re.match(r"^\(\s*:\s*\)", t)
            or re.match(r"^[A-Z][A-Za-z0-9_]*\s*\(", t)
        ):
            lineas.append(f"    {t}")
        else:
            lineas.append(f"    (:) {{ {t} }}")

    return "Main |:\n" + "\n".join(lineas) + "\n:|"


@app.get("/")
def inicio():
    """Sirve la interfaz web principal de composición musical desde static/index.html."""
    resp = make_response(send_from_directory(app.static_folder, "index.html"))
    resp.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    resp.headers["Pragma"] = "no-cache"
    return resp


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

    auto_envolver = bool(datos.get("auto_envolver", False))
    codigo_a_ejecutar = (
        _envolver_codigo_si_hace_falta(datos["codigo"])
        if auto_envolver
        else datos["codigo"]
    )

    resultado = ejecutar(codigo_a_ejecutar, entrada=entrada)
    canales = resultado.get("canales") or []
    resultado["codigo_compilado"] = codigo_a_ejecutar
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

    if len(contenido_ly) > 200_000:
        return jsonify({"ok": False, "error": "El código LilyPond excede el tamaño permitido."}), 400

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

        try:
            res = subprocess.run(
                ["lilypond", "-dsafe", "-o", "partitura", "partitura.ly"],
                cwd=tmpdir,
                capture_output=True,
                text=True,
                timeout=20,
            )
        except subprocess.TimeoutExpired:
            return jsonify({
                "ok": False,
                "disponible": True,
                "error": "Tiempo de espera agotado al compilar la partitura con LilyPond.",
                "paginas_png": [],
                "pdf_b64": "",
            })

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
            try:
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
            except subprocess.TimeoutExpired:
                pass

        return jsonify({
            "ok": True,
            "disponible": True,
            "paginas_png": paginas_png,
            "pdf_b64": pdf_b64,
        })


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto, debug=False)
