import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.request
from http.server import HTTPServer

from antlr4 import InputStream

import analizar
import bazilio
import server


def _ejecutar(codigo, entrada=""):
    arbol = bazilio.parsear(InputStream(codigo))
    salidas = []
    interp = bazilio.Interprete(
        entrada=iter([]),
        salida=salidas.append,
    )
    if entrada:
        import io
        interp._entrada = io.StringIO(entrada)
    interp.cargar(arbol)
    interp.ejecutar()
    return interp, salidas


def _extraer_notas_midi(ruta_mid):
    """Extrae eventos Note On (vel > 0), Program Change y Tempo de un archivo MIDI."""
    with open(ruta_mid, "rb") as f:
        data = f.read()
    assert data[:4] == b"MThd"
    pos = 8 + int.from_bytes(data[4:8], "big")
    notas = []
    programas = []
    tempos = []

    def leer_vlq(buf, idx):
        val = 0
        while True:
            b = buf[idx]
            idx += 1
            val = (val << 7) | (b & 0x7F)
            if not (b & 0x80):
                return val, idx

    while pos < len(data):
        assert data[pos:pos + 4] == b"MTrk"
        ln = int.from_bytes(data[pos + 4:pos + 8], "big")
        trk = data[pos + 8:pos + 8 + ln]
        pos += 8 + ln
        i = 0
        running = None
        while i < len(trk):
            _, i = leer_vlq(trk, i)
            status = trk[i]
            if status == 0xFF:
                meta_type = trk[i + 1]
                meta_len, i = leer_vlq(trk, i + 2)
                payload = trk[i:i + meta_len]
                i += meta_len
                if meta_type == 0x51 and meta_len == 3:
                    us = int.from_bytes(payload, "big")
                    tempos.append(round(60_000_000 / us))
            elif status in (0xF0, 0xF7):
                syx_len, i = leer_vlq(trk, i + 1)
                i += syx_len
            else:
                if status & 0x80:
                    running = status
                    i += 1
                else:
                    status = running
                cmd = status & 0xF0
                if cmd in (0xC0, 0xD0):
                    d1 = trk[i]
                    i += 1
                    if cmd == 0xC0:
                        programas.append(d1)
                else:
                    d1, d2 = trk[i], trk[i + 1]
                    i += 2
                    if cmd == 0x90 and d2 > 0:
                        notas.append(d1)
    return notas, programas, tempos


def _analizar_midi_detallado(ruta_mid):
    """Analiza formato, pistas, canales MIDI, cambios de programa y notas con ticks."""
    with open(ruta_mid, "rb") as f:
        data = f.read()
    assert data[:4] == b"MThd"
    hdr_len = int.from_bytes(data[4:8], "big")
    fmt, ntrks, division = struct.unpack(">HHH", data[8:14])
    pos = 8 + hdr_len
    pistas = []

    def leer_vlq(buf, idx):
        val = 0
        while True:
            b = buf[idx]
            idx += 1
            val = (val << 7) | (b & 0x7F)
            if not (b & 0x80):
                return val, idx

    while pos < len(data):
        assert data[pos:pos + 4] == b"MTrk"
        ln = int.from_bytes(data[pos + 4:pos + 8], "big")
        trk = data[pos + 8:pos + 8 + ln]
        pos += 8 + ln
        i = 0
        tick = 0
        running = None
        pista_info = {"tempos": [], "programas": [], "notas": []}
        while i < len(trk):
            dt, i = leer_vlq(trk, i)
            tick += dt
            status = trk[i]
            if status == 0xFF:
                meta_type = trk[i + 1]
                meta_len, i = leer_vlq(trk, i + 2)
                payload = trk[i:i + meta_len]
                i += meta_len
                if meta_type == 0x51 and meta_len == 3:
                    us = int.from_bytes(payload, "big")
                    pista_info["tempos"].append(round(60_000_000 / us))
            elif status in (0xF0, 0xF7):
                syx_len, i = leer_vlq(trk, i + 1)
                i += syx_len
            else:
                if status & 0x80:
                    running = status
                    i += 1
                else:
                    status = running
                cmd = status & 0xF0
                ch = status & 0x0F
                if cmd in (0xC0, 0xD0):
                    d1 = trk[i]
                    i += 1
                    if cmd == 0xC0:
                        pista_info["programas"].append((ch, d1))
                else:
                    d1, d2 = trk[i], trk[i + 1]
                    i += 2
                    if cmd == 0x90 and d2 > 0:
                        pista_info["notas"].append((ch, d1, tick))
        pistas.append(pista_info)

    return {"formato": fmt, "num_pistas": ntrks, "division": division, "pistas": pistas}


class TestGramaticaYLexer(unittest.TestCase):
    def test_tokens_instrumento_tempo_y_notas(self):
        codigo = 'Main |:\n  instrumento "violin"\n  tempo 95\n  (:) { Bb C#4 }\n:|\n'
        tokens = analizar.listar_tokens(InputStream(codigo))
        tipos = [t for t, _ in tokens]
        textos = [tx for _, tx in tokens]
        self.assertIn("INSTRUMENTO", tipos)
        self.assertIn("TEMPO", tipos)
        self.assertEqual(textos.count("Bb") + textos.count("C#4"), 2)
        idx_bb = textos.index("Bb")
        self.assertEqual(tipos[idx_bb], "NOTA")
        idx_cs = textos.index("C#4")
        self.assertEqual(tipos[idx_cs], "NOTA")


class TestPianoCompleto(unittest.TestCase):
    def test_valores_teclas_blancas_y_negras(self):
        self.assertEqual(bazilio.valor_nota("A0"), 0)
        self.assertEqual(bazilio.valor_nota("A#0"), 0.5)
        self.assertEqual(bazilio.valor_nota("Bb0"), 0.5)
        self.assertEqual(bazilio.valor_nota("B0"), 1)
        self.assertEqual(bazilio.valor_nota("C4"), 23)
        self.assertEqual(bazilio.valor_nota("C"), 23)
        self.assertEqual(bazilio.valor_nota("C#4"), 23.5)
        self.assertEqual(bazilio.valor_nota("Db4"), 23.5)
        self.assertEqual(bazilio.valor_nota("F#4"), 26.5)
        self.assertEqual(bazilio.valor_nota("Bb3"), 21.5)
        self.assertEqual(bazilio.valor_nota("C8"), 51)

    def test_teclas_inexistentes_rechazadas(self):
        invalidas = ["E#", "E#4", "B#", "B#3", "Cb", "Cb4", "Fb", "Fb5", "C#8", "D8", "Ab0", "G0", "C0"]
        for nota in invalidas:
            with self.subTest(nota=nota):
                with self.assertRaises(bazilio.ErrorBazilio) as ctx:
                    bazilio.valor_nota(nota)
                self.assertIn("no existe en el piano", str(ctx.exception))

    def test_error_operar_con_nota_alterada(self):
        casos = [
            "Main |:\n  x <- C#4 + 1\n:|\n",
            "Main |:\n  x <- 1 + Bb3\n:|\n",
            "Main |:\n  x <- F#4 * 2\n:|\n",
            "Main |:\n  x <- Db4 < D4\n:|\n",
            "Main |:\n  l <- { C4 D4 }\n  x <- l[C#4]\n:|\n",
        ]
        for codigo in casos:
            with self.subTest(codigo=codigo):
                with self.assertRaises(bazilio.ErrorBazilio) as ctx:
                    _ejecutar(codigo)
                self.assertIn("no se puede operar con una nota alterada", str(ctx.exception))

    def test_igualdad_enarmonicos(self):
        _, salidas = _ejecutar("Main |:\n  <w> (C#4 = Db4)\n  <w> (Bb3 = A#3)\n:|\n")
        self.assertEqual(salidas, ["1", "1"])

    def test_instrumento_texto_y_numero(self):
        interp, _ = _ejecutar('Main |:\n  instrumento "violin"\n  (:) C4\n:|\n')
        self.assertEqual(interp.instrumento, 40)

        interp2, _ = _ejecutar("Main |:\n  instrumento 73\n  (:) C4\n:|\n")
        self.assertEqual(interp2.instrumento, 73)

        interp_def, _ = _ejecutar("Main |:\n  (:) C4\n:|\n")
        self.assertEqual(interp_def.instrumento, 0)

    def test_instrumento_desconocido(self):
        for codigo in [
            'Main |:\n  instrumento "vuvuzela"\n:|\n',
            "Main |:\n  instrumento 128\n:|\n",
            "Main |:\n  instrumento (0 - 1)\n:|\n",
        ]:
            with self.subTest(codigo=codigo):
                with self.assertRaises(bazilio.ErrorBazilio) as ctx:
                    _ejecutar(codigo)
                self.assertIn("instrumento desconocido", str(ctx.exception))

    def test_tempo_valido_y_fuera_de_rango(self):
        interp, _ = _ejecutar("Main |:\n  tempo 20\n  (:) C4\n  tempo 300\n  (:) D4\n:|\n")
        self.assertEqual(interp.tempo, 300)

        interp_def, _ = _ejecutar("Main |:\n  (:) C4\n:|\n")
        self.assertEqual(interp_def.tempo, 120)

        for bpm in ["19", "301", "0", "(0 - 5)"]:
            with self.subTest(bpm=bpm):
                with self.assertRaises(bazilio.ErrorBazilio) as ctx:
                    _ejecutar(f"Main |:\n  tempo {bpm}\n:|\n")
                self.assertIn("debe estar entre 20 y 300", str(ctx.exception))


class TestMidiYLilyPond(unittest.TestCase):
    def test_mapeo_midi_y_lilypond_teclas_negras(self):
        self.assertEqual(bazilio.nota_a_midi(bazilio.valor_nota("C#4")), 61)
        self.assertEqual(bazilio.nota_a_midi(bazilio.valor_nota("Db4")), 61)
        self.assertEqual(bazilio.nota_a_midi(bazilio.valor_nota("F#4")), 66)
        self.assertEqual(bazilio.nota_a_midi(bazilio.valor_nota("Bb3")), 58)
        self.assertEqual(bazilio.nota_a_midi(bazilio.valor_nota("A#0")), 22)

        self.assertEqual(bazilio.nota_a_lilypond(bazilio.valor_nota("C#4")), "cis'4")
        self.assertEqual(bazilio.nota_a_lilypond(bazilio.valor_nota("Db4")), "des'4")
        self.assertEqual(bazilio.nota_a_lilypond(bazilio.valor_nota("F#4")), "fis'4")
        self.assertEqual(bazilio.nota_a_lilypond(bazilio.valor_nota("Bb3")), "bes4")
        self.assertEqual(bazilio.nota_a_lilypond(bazilio.valor_nota("A#0")), "ais,,,4")

    def test_generacion_ly_y_mid_con_lilypond(self):
        codigo = (
            'Main |:\n'
            '  instrumento "violin"\n'
            '  tempo 96\n'
            '  (:) { C#4 Db4 F#4 Bb3 A#0 }\n'
            ':|\n'
        )
        interp, _ = _ejecutar(codigo)
        with tempfile.TemporaryDirectory() as tmpdir:
            base = os.path.join(tmpdir, "prueba")
            archivos = bazilio.generar_salida(
                interp.partitura,
                base,
                tempo=interp.tempo,
                instrumento=interp.instrumento,
                eventos=interp.eventos,
            )
            ruta_ly = base + ".ly"
            ruta_mid = base + ".mid"
            self.assertTrue(os.path.exists(ruta_ly))
            self.assertTrue(os.path.exists(ruta_mid))
            self.assertIn(ruta_mid, archivos)

            with open(ruta_ly, encoding="utf-8") as f:
                ly = f.read()
            self.assertIn("\\tempo 4 = 96", ly)
            self.assertIn('\\set Staff.midiInstrument = #"violin"', ly)
            self.assertIn("cis'4 des'4 fis'4 bes4 ais,,,4", ly)

            notas_midi, programas, tempos = _extraer_notas_midi(ruta_mid)
            self.assertEqual(notas_midi, [61, 61, 66, 58, 22])
            self.assertIn(40, programas)
            self.assertIn(96, tempos)

    def test_cli_error_operacion_nota_alterada(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ruta = os.path.join(tmpdir, "err.bzl")
            with open(ruta, "w", encoding="utf-8") as f:
                f.write("Main |:\n  x <- C#4 + 1\n:|\n")
            res = subprocess.run(
                [sys.executable, "bazilio.py", ruta],
                capture_output=True,
                text=True,
                cwd=os.path.dirname(os.path.abspath(__file__)),
            )
            self.assertEqual(res.returncode, 1)
            self.assertIn("Error: no se puede operar con una nota alterada", res.stderr)

    def test_generar_midi_puro_y_composicion_propia(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            ruta_mid = os.path.join(tmpdir, "directo.mid")
            bazilio.generar_midi(
                [bazilio.valor_nota("C#4"), bazilio.valor_nota("F#4"),
                 bazilio.valor_nota("Bb3"), bazilio.valor_nota("A#0")],
                ruta_mid,
                tempo=88,
                instrumento=40,
            )
            notas, programas, tempos = _extraer_notas_midi(ruta_mid)
            self.assertEqual(notas, [61, 66, 58, 22])
            self.assertEqual(programas, [40])
            self.assertEqual(tempos, [88])

        comp_mid = os.path.join(os.path.dirname(os.path.abspath(__file__)), "programas", "composicion_piano1.mid")
        comp_ly = os.path.join(os.path.dirname(os.path.abspath(__file__)), "programas", "composicion_piano1.ly")
        self.assertTrue(os.path.exists(comp_mid))
        self.assertTrue(os.path.exists(comp_ly))
        notas, programas, tempos = _extraer_notas_midi(comp_mid)
        self.assertIn(40, programas)
        self.assertIn(73, programas)
        self.assertEqual(programas[-1], 73)
        self.assertEqual(tempos, [108, 136])
        self.assertEqual(notas[-4:], [22, 58, 66, 61])


class TestServidorWeb(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raiz = os.path.dirname(os.path.abspath(__file__))
        cls.carpeta_prueba = os.path.join(cls.raiz, "programas", "test_web_ui")

    def tearDown(self):
        if os.path.exists(self.carpeta_prueba):
            shutil.rmtree(self.carpeta_prueba)

    def test_sanitizar_y_extraer_notas_ly(self):
        self.assertEqual(server.sanitizar_nombre("Mi Canción #1.bzl"), "Mi_Cancion_1")
        self.assertEqual(server.sanitizar_nombre("   "), "MiCancion")
        ly = '\\score {\n  {\n    \\tempo 4 = 110\n    \\set Staff.midiInstrument = #"violin"\n    cis\'4 bes4 ais,,,4\n  }\n}\n'
        notas = server.extraer_notas_de_ly(ly)
        self.assertEqual([n["nota"] for n in notas], ["C#4", "Bb3", "A#0"])
        self.assertEqual([n["midi"] for n in notas], [61, 58, 22])
        self.assertEqual(notas[0]["tempo"], 110)
        self.assertEqual(notas[0]["instrumento"], "violin")

    def test_ejecutar_exito_y_error_sin_estado_enganoso(self):
        cwd_anterior = os.getcwd()
        os.chdir(self.raiz)
        httpd = HTTPServer(("127.0.0.1", 0), server.Handler)
        puerto = httpd.server_address[1]
        hilo = threading.Thread(target=httpd.serve_forever, daemon=True)
        hilo.start()
        try:
            url_exec = f"http://127.0.0.1:{puerto}/ejecutar"
            # 1. Compilación válida con teclas negras, instrumento y tempo
            payload_ok = json.dumps({
                "archivo": "test_web_ui",
                "notas": 'Main |:\n  instrumento "violin"\n  tempo 100\n  (:) { C#4 F#4 Bb3 A#0 }\n:|',
            }).encode("utf-8")
            req = urllib.request.Request(
                url_exec,
                data=payload_ok,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req) as resp:
                data = json.loads(resp.read().decode("utf-8"))

            self.assertTrue(data["exito"])
            self.assertIsNone(data["error"])
            self.assertEqual(data["archivo_bzl"], "test_web_ui.bzl")
            self.assertTrue(data["ruta_bzl"].startswith("/archivo?ruta="))
            for key in ("ruta_ly", "ruta_pdf", "ruta_mid", "ruta_midi", "ruta_wav", "ruta_mp3"):
                self.assertIsNotNone(data[key], key)
            self.assertGreaterEqual(len(data["paginas_png"]), 1)
            self.assertEqual([n["midi"] for n in data["notas_detalle"]], [61, 66, 58, 22])

            # Descarga del .bzl y del PNG renderizado
            with urllib.request.urlopen(f"http://127.0.0.1:{puerto}{data['ruta_bzl']}&download=1") as r_bzl:
                self.assertEqual(r_bzl.status, 200)
                self.assertIn('instrumento "violin"', r_bzl.read().decode("utf-8"))
            with urllib.request.urlopen(f"http://127.0.0.1:{puerto}{data['paginas_png'][0]}") as r_png:
                self.assertEqual(r_png.status, 200)
                self.assertTrue(r_png.read(8).startswith(b"\x89PNG"))

            # 2. Compilación inválida con E#4 usando el mismo título: debe fallar y limpiar artefactos previos
            payload_err = json.dumps({
                "archivo": "test_web_ui",
                "notas": "C4 E#4 D4",
            }).encode("utf-8")
            req_err = urllib.request.Request(
                url_exec,
                data=payload_err,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req_err) as resp_err:
                data_err = json.loads(resp_err.read().decode("utf-8"))

            self.assertFalse(data_err["exito"])
            self.assertIn("no existe en el piano", data_err["error"])
            self.assertIsNone(data_err["ruta_pdf"])
            self.assertIsNone(data_err["ruta_mp3"])
            self.assertEqual(data_err["paginas_png"], [])
        finally:
            httpd.shutdown()
            httpd.server_close()
            os.chdir(cwd_anterior)

    def test_ejecutar_dos_canales_web(self):
        cwd_anterior = os.getcwd()
        os.chdir(self.raiz)
        httpd = HTTPServer(("127.0.0.1", 0), server.Handler)
        puerto = httpd.server_address[1]
        hilo = threading.Thread(target=httpd.serve_forever, daemon=True)
        hilo.start()
        try:
            url_exec = f"http://127.0.0.1:{puerto}/ejecutar"
            payload = json.dumps({
                "archivo": "test_web_ui",
                "notas": (
                    'Main |:\n'
                    '  tempo 108\n'
                    '  canal 1\n'
                    '  clave "sol"\n'
                    '  (:) { E4 F#4 G4 }\n'
                    '  canal 2\n'
                    '  clave "fa"\n'
                    '  instrumento "bajo"\n'
                    '  (:) C3\n'
                    '  silencio\n'
                    '  (:) G3\n'
                    ':|'
                ),
            }).encode("utf-8")
            req = urllib.request.Request(
                url_exec,
                data=payload,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req) as resp:
                data = json.loads(resp.read().decode("utf-8"))

            self.assertTrue(data["exito"])
            self.assertIn("\\new PianoStaff <<", data["contenido_ly"])
            self.assertIn("\\clef bass", data["contenido_ly"])
            self.assertGreaterEqual(len(data["paginas_png"]), 1)
            self.assertEqual([n["tempo"] for n in data["notas_detalle"]][0], 108)
        finally:
            httpd.shutdown()
            httpd.server_close()
            os.chdir(cwd_anterior)


class TestActividad2CanalesYClave(unittest.TestCase):
    def test_tokens_canal_clave_silencio_y_nota_antes_de_proc_id(self):
        codigo = (
            'Main |:\n'
            '  canal 2\n'
            '  clave "fa"\n'
            '  silencio\n'
            '  Acorde Bb C#4\n'
            ':|\n'
            'Acorde a b |: (:) a (:) b :|\n'
        )
        tokens = analizar.listar_tokens(InputStream(codigo))
        tipos = [t for t, _ in tokens]
        textos = [tx for _, tx in tokens]
        self.assertIn("CANAL", tipos)
        self.assertIn("CLAVE", tipos)
        self.assertIn("SILENCIO", tipos)
        self.assertEqual(tipos[textos.index("Bb")], "NOTA")
        self.assertEqual(tipos[textos.index("C#4")], "NOTA")
        self.assertEqual(tipos[textos.index("Acorde")], "PROC_ID")

    def test_canal_rango_y_estado_independiente(self):
        codigo = (
            'Main |:\n'
            '  instrumento "piano"\n'
            '  (:) { C4 D4 }\n'
            '  canal 2\n'
            '  clave "fa"\n'
            '  instrumento "bajo"\n'
            '  silencio\n'
            '  (:) C3\n'
            '  canal 1\n'
            '  (:) E4\n'
            ':|\n'
        )
        interp, _ = _ejecutar(codigo)
        self.assertEqual(interp.canal_actual, 1)
        self.assertEqual(interp.canales[1]["clave"], "sol")
        self.assertEqual(interp.canales[1]["instrumento"], 0)
        self.assertEqual(interp.canales[1]["tiempo"], 3)
        self.assertEqual([e["inicio"] for e in interp.canales[1]["eventos"]], [0, 1, 2])

        self.assertEqual(interp.canales[2]["clave"], "fa")
        self.assertEqual(interp.canales[2]["instrumento"], 32)
        self.assertEqual(interp.canales[2]["tiempo"], 2)
        self.assertEqual([e["inicio"] for e in interp.canales[2]["eventos"]], [1])

        # canal 8 permitido, canales fuera de 1..8 rechazados
        interp8, _ = _ejecutar("Main |:\n  canal 8\n  (:) C4\n:|\n")
        self.assertEqual(interp8.canal_actual, 8)
        for invalido in ["0", "9", "(0 - 1)", "C#4"]:
            with self.subTest(canal=invalido):
                with self.assertRaises(bazilio.ErrorBazilio):
                    _ejecutar(f"Main |:\n  canal {invalido}\n:|\n")

    def test_clave_valida_e_invalida_y_silencio(self):
        interp, _ = _ejecutar('Main |:\n  canal 1\n  clave "SOL"\n  canal 2\n  clave "fa"\n  silencio\n  silencio\n  (:) C3\n:|\n')
        self.assertEqual(interp.canales[1]["clave"], "sol")
        self.assertEqual(interp.canales[2]["clave"], "fa")
        self.assertEqual(interp.canales[2]["tiempo"], 3)
        self.assertEqual(interp.canales[2]["eventos"][0]["inicio"], 2)

        with self.assertRaises(bazilio.ErrorBazilio) as ctx:
            _ejecutar('Main |:\n  clave "do"\n:|\n')
        self.assertIn("sol", str(ctx.exception))
        self.assertIn("fa", str(ctx.exception))

    def test_lilypond_dos_manos_pianostaff_claves_y_silencios(self):
        codigo = (
            'Main |:\n'
            '  tempo 110\n'
            '  canal 1\n'
            '  (:) { E4 E4 F4 G4 }\n'
            '  canal 2\n'
            '  clave "fa"\n'
            '  instrumento "bajo"\n'
            '  Acorde C3 G3\n'
            ':|\n'
            'Acorde grave quinta |: (:) grave silencio (:) quinta silencio :|\n'
        )
        res = bazilio.ejecutar(codigo)
        ly = bazilio.a_lilypond(res)
        self.assertIn("\\new PianoStaff <<", ly)
        self.assertNotIn("\\new StaffGroup", ly)
        self.assertIn('\\new Staff = "canal1"', ly)
        self.assertIn('\\new Staff = "canal2"', ly)
        self.assertIn("\\clef treble", ly)
        self.assertIn("\\clef bass", ly)
        self.assertIn('\\set Staff.midiInstrument = #"acoustic grand"', ly)
        self.assertIn('\\set Staff.midiInstrument = #"acoustic bass"', ly)
        self.assertIn("c4 r4 g4", ly)
        self.assertIn("\\midi { \\tempo 4 = 110 }", ly)

        with tempfile.TemporaryDirectory() as tmpdir:
            base = os.path.join(tmpdir, "dos_manos")
            archivos = bazilio.generar_salida(
                res["partitura"],
                base,
                tempo=res["tempo"],
                instrumento=res["instrumento"],
                eventos=res["eventos"],
                canales=res["canales"],
            )
            self.assertTrue(os.path.exists(base + ".pdf"))
            self.assertTrue(os.path.exists(base + ".mid"))
            self.assertIn(base + ".mid", archivos)
            info = _analizar_midi_detallado(base + ".mid")
            self.assertEqual(info["formato"], 1)
            self.assertEqual(info["num_pistas"], 3)
            self.assertEqual(info["pistas"][0]["tempos"], [110])
            self.assertIn((0, 0), info["pistas"][1]["programas"])
            self.assertIn((1, 32), info["pistas"][2]["programas"])

    def test_lilypond_staffgroup_tres_canales_y_midi_puro_multicanal(self):
        codigo = (
            'Main |:\n'
            '  tempo 120\n'
            '  canal 1\n'
            '  instrumento "piano"\n'
            '  (:) C4\n'
            '  canal 2\n'
            '  clave "fa"\n'
            '  instrumento "bajo"\n'
            '  silencio\n'
            '  (:) C3\n'
            '  canal 3\n'
            '  instrumento "flauta"\n'
            '  (:) G5\n'
            ':|\n'
        )
        res = bazilio.ejecutar(codigo)
        ly = bazilio.a_lilypond(res)
        self.assertIn("\\new StaffGroup <<", ly)
        self.assertNotIn("\\new PianoStaff", ly)
        self.assertIn("r4 c4", ly)
        self.assertIn('\\set Staff.midiInstrument = #"flute"', ly)

        with tempfile.TemporaryDirectory() as tmpdir:
            ruta_mid = os.path.join(tmpdir, "tres.mid")
            bazilio.a_midi(res, ruta_mid)
            info = _analizar_midi_detallado(ruta_mid)
            self.assertEqual(info["formato"], 1)
            self.assertEqual(info["num_pistas"], 4)
            self.assertEqual(info["pistas"][0]["tempos"], [120])
            self.assertEqual(info["pistas"][1]["programas"], [(0, 0)])
            self.assertEqual(info["pistas"][2]["programas"], [(1, 32)])
            self.assertEqual(info["pistas"][3]["programas"], [(2, 73)])
            # Canal 2 empezó tras 1 silencio -> tick 480
            self.assertEqual(info["pistas"][2]["notas"], [(1, 48, 480)])

    def test_composicion_propia_dos_manos(self):
        raiz = os.path.dirname(os.path.abspath(__file__))
        bzl = os.path.join(raiz, "programas", "composicion_dos_manos.bzl")
        ly_path = os.path.join(raiz, "programas", "composicion_dos_manos.ly")
        mid_path = os.path.join(raiz, "programas", "composicion_dos_manos.mid")
        pdf_path = os.path.join(raiz, "programas", "composicion_dos_manos.pdf")

        for ruta in (bzl, ly_path, mid_path, pdf_path):
            self.assertTrue(os.path.exists(ruta), f"Falta {ruta}")

        with open(bzl, encoding="utf-8") as f:
            fuente = f.read()
        self.assertIn("#", fuente)
        self.assertIn("b", fuente)
        self.assertIn("silencio", fuente)
        res = bazilio.ejecutar(fuente)

        por_canal = {c["canal"]: c for c in res["canales"]}
        self.assertEqual(sorted(por_canal.keys()), [1, 2])
        self.assertEqual(por_canal[1]["clave"], "sol")
        self.assertEqual(por_canal[2]["clave"], "fa")
        self.assertGreaterEqual(len(por_canal[1]["eventos"]), 16)
        self.assertGreaterEqual(por_canal[2]["eventos"][-1]["inicio"] + 1, 16)

        with open(ly_path, encoding="utf-8") as f:
            ly = f.read()
        self.assertIn("\\new PianoStaff <<", ly)
        self.assertIn("\\clef treble", ly)
        self.assertIn("\\clef bass", ly)
        self.assertIn("r4", ly)

        info = _analizar_midi_detallado(mid_path)
        self.assertEqual(info["formato"], 1)
        self.assertEqual(info["num_pistas"], 3)
        self.assertEqual(info["pistas"][0]["tempos"], [104])


if __name__ == "__main__":
    unittest.main()
