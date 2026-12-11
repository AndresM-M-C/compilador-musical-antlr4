import base64
import os
import re

import pytest

from app import app


RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture()
def cliente():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_raiz_sirve_index_y_elementos_web(cliente):
    resp = cliente.get("/")
    assert resp.status_code == 200
    html = resp.get_data(as_text=True)
    assert "<select" in html and 'id="ejemplos"' in html
    assert "<svg" in html and 'id="rollo"' in html
    assert 'id="teclado"' in html
    assert "Reproducir" in html and "Detener" in html
    assert "triangle" in html
    assert "440 * Math.pow(2, (midi - 69) / 12)" in html
    assert "audio/midi" in html
    assert "/api/ejemplos" in html and "/api/ejecutar" in html
    assert 'id="quick-instrumento"' in html
    assert 'id="quick-tempo"' in html
    assert "Natural" in html and "Bemol" in html and "Sostenido" in html
    assert 'id="descargar-bzl"' in html
    assert "Partitura" in html and "Compases" in html and ".ly" in html


def test_salud_ok(cliente):
    resp = cliente.get("/salud")
    assert resp.status_code == 200
    datos = resp.get_json()
    assert datos["estado"] == "ok"


def test_api_ejemplos_lista_ordenada(cliente):
    resp = cliente.get("/api/ejemplos")
    assert resp.status_code == 200
    datos = resp.get_json()
    assert isinstance(datos, list) and len(datos) >= 1
    nombres = [item["nombre"] for item in datos]
    assert nombres == sorted(nombres)
    assert "dos_manos" in nombres
    for item in datos:
        assert isinstance(item["nombre"], str) and item["nombre"]
        assert isinstance(item["codigo"], str) and item["codigo"]


def test_api_ejecutar_un_canal_con_salida_y_notas(cliente):
    codigo = 'Main |:\n  <w> "Hola"\n  (:) { C4 E4 G4 }\n:|\n'
    resp = cliente.post("/api/ejecutar", json={"codigo": codigo})
    assert resp.status_code == 200
    datos = resp.get_json()
    assert datos["ok"] is True
    assert datos["salida"] == ["Hola"]
    assert datos["tempo"] == 120
    assert len(datos["canales"]) == 1
    eventos = datos["canales"][0]["eventos"]
    assert [e["midi"] for e in eventos] == [60, 64, 67]
    assert "\\score" in datos["lilypond"]
    midi_bytes = base64.b64decode(datos["midi_b64"])
    assert midi_bytes[:4] == b"MThd"


def test_api_ejecutar_dos_manos_23_notas(cliente):
    ruta = os.path.join(RAIZ, "ejemplos", "dos_manos.bzl")
    with open(ruta, encoding="utf-8") as f:
        codigo = f.read()

    resp = cliente.post("/api/ejecutar", json={"codigo": codigo})
    assert resp.status_code == 200
    datos = resp.get_json()
    assert datos["ok"] is True
    assert datos["tempo"] == 110
    assert len(datos["canales"]) == 2
    assert len(datos["canales"][0]["eventos"]) == 15
    assert len(datos["canales"][1]["eventos"]) == 8
    total_notas = sum(len(c["eventos"]) for c in datos["canales"])
    assert total_notas == 23

    assert "\\new PianoStaff <<" in datos["lilypond"]
    assert "\\clef treble" in datos["lilypond"]
    assert "\\clef bass" in datos["lilypond"]

    midi_bytes = base64.b64decode(datos["midi_b64"])
    assert midi_bytes[:4] == b"MThd"
    assert midi_bytes.count(b"MTrk") == 3


def test_api_ejecutar_sin_notas_devuelve_campos_vacios(cliente):
    resp = cliente.post(
        "/api/ejecutar",
        json={"codigo": 'Main |: <?> x <w> (x + 1) :|', "entrada": "41"},
    )
    assert resp.status_code == 200
    datos = resp.get_json()
    assert datos["ok"] is True
    assert datos["salida"] == ["42"]
    assert datos["canales"] == []
    assert datos["lilypond"] == ""
    assert datos["midi_b64"] == ""


def test_api_ejecutar_error_programa_responde_200_ok_false(cliente):
    for malo in ("Main |: (:) E#4 :|", "Main |: 1 / 0 :|", "Main |: :|:"):
        resp = cliente.post("/api/ejecutar", json={"codigo": malo})
        assert resp.status_code == 200
        datos = resp.get_json()
        assert datos["ok"] is False
        assert isinstance(datos["error"], str) and datos["error"]
        assert datos["lilypond"] == ""
        assert datos["midi_b64"] == ""


def test_api_ejecutar_peticion_mal_formada_responde_400(cliente):
    for carga in (None, "texto", {}, {"codigo": 123}, {"entrada": "1"}):
        if carga is None:
            resp = cliente.post("/api/ejecutar", data="no es json", content_type="application/json")
        else:
            resp = cliente.post("/api/ejecutar", json=carga)
        assert resp.status_code == 400
        datos = resp.get_json()
        assert datos["ok"] is False
        assert "codigo" in datos["error"]


def test_version_antlr_coincide_con_requirements():
    parser_py = os.path.join(RAIZ, "bazilio", "parser", "BazilioParser.py")
    req_txt = os.path.join(RAIZ, "requirements.txt")
    with open(parser_py, encoding="utf-8") as f:
        primera = f.readline()
    m = re.search(r"ANTLR\s+([0-9]+\.[0-9]+\.[0-9]+)", primera)
    assert m is not None, f"No se encontró versión ANTLR en {primera}"
    version_parser = m.group(1)
    with open(req_txt, encoding="utf-8") as f:
        reqs = f.read()
    assert f"antlr4-python3-runtime=={version_parser}" in reqs


def test_api_partitura_renderiza_o_informa_disponibilidad(cliente):
    resp_400 = cliente.post("/api/partitura", json={})
    assert resp_400.status_code == 400

    ruta = os.path.join(RAIZ, "ejemplos", "dos_manos.bzl")
    with open(ruta, encoding="utf-8") as f:
        codigo = f.read()
    res_ej = cliente.post("/api/ejecutar", json={"codigo": codigo}).get_json()
    resp = cliente.post("/api/partitura", json={"lilypond": res_ej["lilypond"]})
    assert resp.status_code == 200
    datos = resp.get_json()
    assert datos["ok"] is True
    assert base64.b64decode(datos["pdf_b64"]).startswith(b"%PDF")
    assert len(datos["paginas_png"]) >= 1
    assert datos["paginas_png"][0].startswith("data:image/png;base64,")
