import base64
import glob
import os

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


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
