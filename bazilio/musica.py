import os
import shutil
import struct
import subprocess
import unicodedata


class ErrorBazilio(Exception):
    """Error de sintaxis o de ejecución de un programa Bazilio."""


NOTA_MIN, NOTA_MAX = 0, 51
TEMPO_MIN, TEMPO_MAX, TEMPO_DEFECTO = 20, 300, 120
INSTRUMENTO_DEFECTO = 0
MAX_CANALES = 8

_POSICION = {"C": 0, "D": 1, "E": 2, "F": 3, "G": 4, "A": 5, "B": 6}
_SEMITONOS_DIATONICOS = (0, 2, 4, 5, 7, 9, 11)
_BEMOL_LILYPOND = {
    "D": "des",
    "E": "es",
    "G": "ges",
    "A": "as",
    "B": "bes",
}

# Lista oficial de los 128 instrumentos General MIDI reconocidos por LilyPond (0..127).
INSTRUMENTOS_GM = (
    "acoustic grand", "bright acoustic", "electric grand", "honky-tonk",
    "electric piano 1", "electric piano 2", "harpsichord", "clav",
    "celesta", "glockenspiel", "music box", "vibraphone",
    "marimba", "xylophone", "tubular bells", "dulcimer",
    "drawbar organ", "percussive organ", "rock organ", "church organ",
    "reed organ", "accordion", "harmonica", "concertina",
    "acoustic guitar (nylon)", "acoustic guitar (steel)",
    "electric guitar (jazz)", "electric guitar (clean)",
    "electric guitar (muted)", "overdriven guitar",
    "distorted guitar", "guitar harmonics",
    "acoustic bass", "electric bass (finger)",
    "electric bass (pick)", "fretless bass",
    "slap bass 1", "slap bass 2", "synth bass 1", "synth bass 2",
    "violin", "viola", "cello", "contrabass",
    "tremolo strings", "pizzicato strings", "orchestral harp", "timpani",
    "string ensemble 1", "string ensemble 2",
    "synthstrings 1", "synthstrings 2",
    "choir aahs", "voice oohs", "synth voice", "orchestra hit",
    "trumpet", "trombone", "tuba", "muted trumpet",
    "french horn", "brass section", "synthbrass 1", "synthbrass 2",
    "soprano sax", "alto sax", "tenor sax", "baritone sax",
    "oboe", "english horn", "bassoon", "clarinet",
    "piccolo", "flute", "recorder", "pan flute",
    "blown bottle", "shakuhachi", "whistle", "ocarina",
    "lead 1 (square)", "lead 2 (sawtooth)", "lead 3 (calliope)", "lead 4 (chiff)",
    "lead 5 (charang)", "lead 6 (voice)", "lead 7 (fifths)", "lead 8 (bass+lead)",
    "pad 1 (new age)", "pad 2 (warm)", "pad 3 (polysynth)", "pad 4 (choir)",
    "pad 5 (bowed)", "pad 6 (metallic)", "pad 7 (halo)", "pad 8 (sweep)",
    "fx 1 (rain)", "fx 2 (soundtrack)", "fx 3 (crystal)", "fx 4 (atmosphere)",
    "fx 5 (brightness)", "fx 6 (goblins)", "fx 7 (echoes)", "fx 8 (sci-fi)",
    "sitar", "banjo", "shamisen", "koto",
    "kalimba", "bagpipe", "fiddle", "shanai",
    "tinkle bell", "agogo", "steel drums", "woodblock",
    "taiko drum", "melodic tom", "synth drum", "reverse cymbal",
    "guitar fret noise", "breath noise", "seashore", "bird tweet",
    "telephone ring", "helicopter", "applause", "gunshot",
)

_ALIAS_INSTRUMENTOS = {
    "piano": 0,
    "piano acustico": 0,
    "gran piano": 0,
    "piano brillante": 1,
    "piano electrico": 4,
    "clavecin": 6,
    "clavicordio": 7,
    "celesta": 8,
    "caja de musica": 10,
    "vibrafono": 11,
    "marimba": 12,
    "xilofono": 13,
    "campanas tubulares": 14,
    "organo": 19,
    "organo de iglesia": 19,
    "acordeon": 21,
    "armonica": 22,
    "guitarra": 24,
    "guitarra acustica": 24,
    "guitarra clasica": 24,
    "guitarra electrica": 27,
    "guitarra distorsionada": 30,
    "bajo": 32,
    "bajo acustico": 32,
    "bajo electrico": 33,
    "violin": 40,
    "viola": 41,
    "chelo": 42,
    "violonchelo": 42,
    "contrabajo": 43,
    "pizzicato": 45,
    "arpa": 46,
    "timbales": 47,
    "cuerdas": 48,
    "coro": 52,
    "trompeta": 56,
    "trombon": 57,
    "tuba": 58,
    "trompa": 60,
    "corno frances": 60,
    "metales": 61,
    "saxo": 65,
    "saxofon": 65,
    "saxofon alto": 65,
    "saxofon tenor": 66,
    "oboe": 68,
    "corno ingles": 69,
    "fagot": 70,
    "clarinete": 71,
    "flautin": 72,
    "flauta": 73,
    "flauta dulce": 74,
    "flauta de pan": 75,
    "silbato": 78,
    "ocarina": 79,
    "sitar": 104,
    "banjo": 105,
    "gaita": 109,
    "bateria": 118,
    "tambores": 118,
}

_MAPA_INSTRUMENTOS = {nombre: idx for idx, nombre in enumerate(INSTRUMENTOS_GM)}
_MAPA_INSTRUMENTOS.update(_ALIAS_INSTRUMENTOS)
NOMBRE_LILYPOND = {idx: nombre for idx, nombre in enumerate(INSTRUMENTOS_GM)}


def _normalizar_texto(texto):
    sin_acentos = "".join(
        c for c in unicodedata.normalize("NFD", texto)
        if unicodedata.category(c) != "Mn"
    )
    return " ".join(sin_acentos.lower().split())


def resolver_instrumento(valor):
    """Convierte un nombre o entero 0..127 en su código de programa General MIDI."""
    if isinstance(valor, str):
        clave = _normalizar_texto(valor)
        if clave in _MAPA_INSTRUMENTOS:
            return _MAPA_INSTRUMENTOS[clave]
        raise ErrorBazilio("instrumento desconocido")
    if isinstance(valor, int) and not isinstance(valor, bool) and 0 <= valor <= 127:
        return valor
    raise ErrorBazilio("instrumento desconocido")


class NotaAlterada(float):
    """Representa una tecla negra (media tecla) preservando su grafía original."""

    def __new__(cls, valor, texto=""):
        obj = super().__new__(cls, valor)
        obj.texto = texto
        return obj


def _parsear_nota_texto(texto):
    letra = texto[0]
    resto = texto[1:]
    alteracion = ""
    if resto and resto[0] in ("#", "b"):
        alteracion = resto[0]
        resto = resto[1:]
    octava = int(resto) if resto else 4
    return letra, alteracion, octava


def valor_nota(texto):
    """'C4' -> 23, 'C#4'/'Db4' -> 23.5, 'C' -> 23, 'A0' -> 0, 'C8' -> 51."""
    letra, alteracion, octava = _parsear_nota_texto(texto)

    if (letra in ("E", "B") and alteracion == "#") or (
        letra in ("C", "F") and alteracion == "b"
    ):
        raise ErrorBazilio(f"la nota {texto} no existe en el piano.")

    if octava == 0:
        if letra not in ("A", "B") or (letra == "A" and alteracion == "b"):
            raise ErrorBazilio(f"la nota {texto} no existe en el piano.")
        base = 0 if letra == "A" else 1
    else:
        base = 2 + 7 * (octava - 1) + _POSICION[letra]

    delta = 0.5 if alteracion == "#" else (-0.5 if alteracion == "b" else 0)
    valor = base + delta

    if not NOTA_MIN <= valor <= NOTA_MAX:
        raise ErrorBazilio(f"la nota {texto} no existe en el piano.")

    if isinstance(valor, float):
        return NotaAlterada(valor, texto)
    return valor


def _octava_marcas(octava):
    return "'" * (octava - 3) if octava > 3 else "," * (3 - octava)


def _descomponer_nota(valor):
    """Valida y devuelve (octava, paso_diatonico, semitono_extra, nombre_lilypond)."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ErrorBazilio(
            f"Se intentó tocar el valor {valor}, que no es una nota válida.")
    if not NOTA_MIN <= valor <= NOTA_MAX:
        raise ErrorBazilio(
            f"Se intentó tocar el valor {valor}, fuera del rango del piano (0 a 51).")

    if isinstance(valor, NotaAlterada) and valor.texto:
        letra, alteracion, octava = _parsear_nota_texto(valor.texto)
        paso = _POSICION[letra]
        extra = 1 if alteracion == "#" else -1
        nombre = (
            f"{letra.lower()}is"
            if alteracion == "#"
            else _BEMOL_LILYPOND[letra]
        )
        return octava, paso, extra, nombre

    doble = round(valor * 2)
    if abs(valor * 2 - doble) > 1e-9:
        raise ErrorBazilio(
            f"Se intentó tocar el valor {valor}, que no corresponde a ninguna tecla del piano.")

    if doble % 2 == 0:
        ent = doble // 2
        if ent < 2:
            return 0, 5 + ent, 0, ("a", "b")[ent]
        k = ent - 2
        octava, paso = 1 + k // 7, k % 7
        return octava, paso, 0, "cdefgab"[paso]

    base_int = (doble - 1) // 2
    if base_int == 0:
        return 0, 5, 1, "ais"
    if base_int == 1:
        raise ErrorBazilio(
            f"la nota con valor {valor} no existe en el piano.")
    k = base_int - 2
    octava, paso = 1 + k // 7, k % 7
    alteradas = {0: "cis", 1: "dis", 3: "fis", 4: "gis", 5: "bes"}
    if paso not in alteradas:
        raise ErrorBazilio(
            f"la nota con valor {valor} no existe en el piano.")
    return octava, paso, 1, alteradas[paso]


def nota_a_lilypond(valor):
    """Convierte un valor de nota Bazilio en su notación LilyPond de negra."""
    octava, _, _, nombre = _descomponer_nota(valor)
    return f"{nombre}{_octava_marcas(octava)}4"


def nota_a_midi(valor):
    """Convierte un valor de nota Bazilio en su número MIDI (21..108)."""
    octava, paso, extra, _ = _descomponer_nota(valor)
    return 12 * (octava + 1) + _SEMITONOS_DIATONICOS[paso] + extra


def _vlq(n):
    """Codifica un entero no negativo en Variable Length Quantity para MIDI."""
    bytes_out = [n & 0x7F]
    n >>= 7
    while n:
        bytes_out.append((n & 0x7F) | 0x80)
        n >>= 7
    return bytes(reversed(bytes_out))


def _eventos_efectivos(partitura, tempo=TEMPO_DEFECTO, instrumento=INSTRUMENTO_DEFECTO, eventos=None):
    if eventos is not None:
        return eventos
    return [("tempo", tempo), ("instrumento", instrumento)] + [
        ("nota", v) for v in partitura
    ]


def _canales_activos(canales):
    """Devuelve los pares (numero, datos) de canales con al menos una nota."""
    if isinstance(canales, list):
        return sorted(
            [(c["canal"], c) for c in canales if c.get("eventos")],
            key=lambda par: par[0],
        )
    return [(n, canales[n]) for n in sorted(canales) if canales[n]["eventos"]]


def _pista_midi_canal(num, c, tpqn):
    """Construye una pista MIDI (bytes) para un canal Bazilio dado."""
    midi_ch = (num - 1) & 0x0F
    pista = bytearray()
    nombre = f"canal{num}".encode("ascii")
    pista += b"\x00\xFF\x03" + _vlq(len(nombre)) + nombre
    pista += b"\x00" + bytes([0xC0 | midi_ch, c["instrumento"]])

    t_ticks = 0
    for e in sorted(c["eventos"], key=lambda ev: ev["inicio"]):
        inicio_ticks = e["inicio"] * tpqn
        dur_ticks = e["dur"] * tpqn
        delta_on = max(0, inicio_ticks - t_ticks)
        midi_note = e["midi"] if "midi" in e and "nota" not in e else nota_a_midi(e["nota"])
        pista += _vlq(delta_on) + bytes([0x90 | midi_ch, midi_note, 96])
        pista += _vlq(dur_ticks) + bytes([0x80 | midi_ch, midi_note, 0])
        t_ticks = inicio_ticks + dur_ticks

    pista += b"\x00\xFF\x2F\x00"
    return bytes(pista)


def midi_bytes(partitura, tempo=TEMPO_DEFECTO, instrumento=INSTRUMENTO_DEFECTO,
               eventos=None, canales=None):
    """Construye los bytes de un archivo MIDI estándar (.mid)."""
    tpqn = 480
    if canales is not None:
        activos = _canales_activos(canales)
        us_per_beat = round(60_000_000 / tempo)
        pista_tempo = bytearray()
        pista_tempo += b"\x00\xFF\x51\x03" + us_per_beat.to_bytes(3, "big")
        pista_tempo += b"\x00\xFF\x2F\x00"

        pistas = [bytes(pista_tempo)] + [
            _pista_midi_canal(num, c, tpqn) for num, c in activos
        ]
        header = b"MThd" + struct.pack(">IHHH", 6, 1, len(pistas), tpqn)
        cuerpo = b"".join(
            b"MTrk" + struct.pack(">I", len(p)) + p for p in pistas
        )
        return header + cuerpo

    lista_eventos = _eventos_efectivos(partitura, tempo, instrumento, eventos)
    pista = bytearray()
    tiene_tempo = False
    tiene_inst = False

    for tipo, _ in lista_eventos:
        if tipo == "tempo":
            tiene_tempo = True
        elif tipo == "instrumento":
            tiene_inst = True
        elif tipo == "nota":
            break

    if not tiene_tempo:
        us_per_beat = round(60_000_000 / tempo)
        pista += b"\x00\xFF\x51\x03" + us_per_beat.to_bytes(3, "big")
    if not tiene_inst:
        pista += b"\x00\xC0" + bytes([instrumento])

    for tipo, val in lista_eventos:
        if tipo == "tempo":
            us_per_beat = round(60_000_000 / val)
            pista += b"\x00\xFF\x51\x03" + us_per_beat.to_bytes(3, "big")
        elif tipo == "instrumento":
            pista += b"\x00\xC0" + bytes([val])
        elif tipo == "nota":
            midi_note = nota_a_midi(val)
            pista += b"\x00\x90" + bytes([midi_note, 96])
            pista += _vlq(tpqn) + b"\x80" + bytes([midi_note, 0])

    pista += b"\x00\xFF\x2F\x00"
    header = b"MThd" + struct.pack(">IHHH", 6, 0, 1, tpqn)
    track_hdr = b"MTrk" + struct.pack(">I", len(pista))
    return header + track_hdr + bytes(pista)


def generar_midi(partitura, ruta_mid, tempo=TEMPO_DEFECTO, instrumento=INSTRUMENTO_DEFECTO,
                 eventos=None, canales=None):
    """Genera un archivo MIDI estándar (.mid) en disco."""
    datos = midi_bytes(
        partitura,
        tempo=tempo,
        instrumento=instrumento,
        eventos=eventos,
        canales=canales,
    )
    with open(ruta_mid, "wb") as f:
        f.write(datos)
    return ruta_mid


def _voz(num, c, indent="    "):
    """Genera el bloque \\new Staff de LilyPond para un canal."""
    clave = "treble" if c["clave"] == "sol" else "bass"
    fin = 0
    notas = []
    for e in sorted(c["eventos"], key=lambda ev: ev["inicio"]):
        if e["inicio"] > fin:
            notas += ["r4"] * (e["inicio"] - fin)
        notas.append(nota_a_lilypond(e["nota"]))
        fin = e["inicio"] + e["dur"]

    inner = indent + "  "
    lineas = [
        f'{indent}\\new Staff = "canal{num}" {{',
        f"{inner}\\clef {clave}",
    ]
    if c["instrumento"] in NOMBRE_LILYPOND:
        nombre_gm = NOMBRE_LILYPOND[c["instrumento"]]
        lineas.append(f'{inner}\\set Staff.midiInstrument = #"{nombre_gm}"')
    lineas.append(f"{inner}\\absolute {{")
    for i in range(0, len(notas), 8):
        lineas.append(f"{inner}  " + " ".join(notas[i:i + 8]))
    lineas.append(f"{inner}}}")
    lineas.append(f"{indent}}}")
    return "\n".join(lineas)


def texto_lilypond(partitura, tempo=TEMPO_DEFECTO, instrumento=INSTRUMENTO_DEFECTO,
                   eventos=None, canales=None):
    """Genera el código fuente completo de LilyPond."""
    if canales is not None:
        activos = _canales_activos(canales)
        if len(activos) == 0:
            cuerpo_score = (
                '  \\new Staff = "canal1" {\n'
                "    \\clef treble\n"
                "    \\absolute { }\n"
                "  }"
            )
        elif len(activos) == 1:
            num, c = activos[0]
            cuerpo_score = _voz(num, c, indent="  ")
        else:
            cont = "PianoStaff" if len(activos) == 2 else "StaffGroup"
            voces = "\n".join(_voz(num, c, indent="    ") for num, c in activos)
            cuerpo_score = f"  \\new {cont} <<\n{voces}\n  >>"
        return (
            '\\version "2.24.4"\n'
            "\\score {\n"
            f"{cuerpo_score}\n"
            "  \\layout { }\n"
            f"  \\midi {{ \\tempo 4 = {tempo} }}\n"
            "}\n"
        )

    lista_eventos = _eventos_efectivos(partitura, tempo, instrumento, eventos)
    lineas_cuerpo = []
    notas_linea = []
    tempo_inicial_emitido = False
    inst_inicial_emitido = False
    primera_nota_vista = False

    def vaciar_notas():
        if notas_linea:
            for i in range(0, len(notas_linea), 8):
                lineas_cuerpo.append("    " + " ".join(notas_linea[i:i + 8]))
            notas_linea.clear()

    for tipo, val in lista_eventos:
        if tipo == "tempo":
            vaciar_notas()
            lineas_cuerpo.append(f"    \\tempo 4 = {val}")
            if not primera_nota_vista:
                tempo_inicial_emitido = True
        elif tipo == "instrumento":
            vaciar_notas()
            nombre_gm = INSTRUMENTOS_GM[val]
            lineas_cuerpo.append(f'    \\set Staff.midiInstrument = #"{nombre_gm}"')
            if not primera_nota_vista:
                inst_inicial_emitido = True
        elif tipo == "nota":
            if not primera_nota_vista:
                primera_nota_vista = True
                cabecera = []
                if not tempo_inicial_emitido:
                    cabecera.append(f"    \\tempo 4 = {tempo}")
                if not inst_inicial_emitido:
                    nombre_gm = INSTRUMENTOS_GM[instrumento]
                    cabecera.append(f'    \\set Staff.midiInstrument = #"{nombre_gm}"')
                if cabecera:
                    lineas_cuerpo = cabecera + lineas_cuerpo
            notas_linea.append(nota_a_lilypond(val))

    vaciar_notas()
    cuerpo = "\n".join(lineas_cuerpo)
    return (
        '\\version "2.24.4"\n'
        "\\score {\n"
        "  {\n"
        f"{cuerpo}\n"
        "  }\n"
        "  \\layout { }\n"
        "  \\midi { }\n"
        "}\n"
    )


def a_lilypond(resultado):
    """Genera texto LilyPond a partir del resultado devuelto por ejecutar()."""
    return texto_lilypond(
        resultado.get("partitura", []),
        tempo=resultado.get("tempo", TEMPO_DEFECTO),
        instrumento=resultado.get("instrumento", INSTRUMENTO_DEFECTO),
        eventos=resultado.get("eventos"),
        canales=resultado.get("canales"),
    )


def a_midi(resultado, ruta_mid=None):
    """Genera bytes MIDI (o escribe en ruta_mid si se proporciona)."""
    kwargs = dict(
        tempo=resultado.get("tempo", TEMPO_DEFECTO),
        instrumento=resultado.get("instrumento", INSTRUMENTO_DEFECTO),
        eventos=resultado.get("eventos"),
        canales=resultado.get("canales"),
    )
    partitura = resultado.get("partitura", [])
    if ruta_mid is None:
        return midi_bytes(partitura, **kwargs)
    return generar_midi(partitura, ruta_mid, **kwargs)


def generar_salida(partitura, base, solo_ly=False, aviso=print,
                   tempo=TEMPO_DEFECTO, instrumento=INSTRUMENTO_DEFECTO,
                   eventos=None, canales=None):
    """Escribe .ly y, cuando están disponibles, genera PDF, MIDI, WAV y MP3."""
    ruta_ly = base + ".ly"
    contenido_ly = texto_lilypond(
        partitura, tempo=tempo, instrumento=instrumento, eventos=eventos, canales=canales
    )

    with open(ruta_ly, "w", encoding="utf-8", newline="\n") as f:
        f.write(contenido_ly)
        f.flush()
        os.fsync(f.fileno())

    generados = [ruta_ly]
    if solo_ly:
        return generados

    dir_trabajo = os.path.dirname(ruta_ly) or "."
    nombre_ly = os.path.basename(ruta_ly)
    nombre_base = os.path.splitext(nombre_ly)[0]

    def correr(cmd, descripcion, cwd=None):
        if shutil.which(cmd[0]) is None:
            aviso(f"Aviso: no se encontró «{cmd[0]}», no se generó {descripcion}.")
            return False
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
        if r.returncode != 0:
            detalle = r.stderr.strip()
            aviso(f"Aviso: falló {cmd[0]} al generar {descripcion}:\n{detalle}")
            return False
        return True

    sf2_candidatos = [
        "/usr/share/sounds/sf2/FluidR3_GM.sf2",
        "/usr/share/soundfonts/FluidR3_GM.sf2",
    ]
    sf2_path = next((p for p in sf2_candidatos if os.path.exists(p)), sf2_candidatos[0])

    wav_file = nombre_base + ".wav"
    midi_file = nombre_base + ".midi"
    mid_file = nombre_base + ".mid"
    mp3_file = nombre_base + ".mp3"

    ruta_mid = os.path.join(dir_trabajo, mid_file)
    ruta_midi = os.path.join(dir_trabajo, midi_file)

    if correr(["lilypond", "-o", nombre_base, nombre_ly], "el PDF y el MIDI", cwd=dir_trabajo):
        generados += [
            os.path.join(dir_trabajo, nombre_base + ".pdf"),
            ruta_midi,
        ]
        if os.path.exists(ruta_midi):
            shutil.copyfile(ruta_midi, ruta_mid)
            generados.append(ruta_mid)
        if correr(["fluidsynth", "-ni", "-F", wav_file, sf2_path, midi_file], "el WAV", cwd=dir_trabajo):
            generados.append(os.path.join(dir_trabajo, wav_file))
            if correr(["ffmpeg", "-y", "-loglevel", "error", "-i", wav_file, "-codec:a", "libmp3lame", "-qscale:a", "2", mp3_file], "el MP3", cwd=dir_trabajo):
                generados.append(os.path.join(dir_trabajo, mp3_file))
    else:
        generar_midi(
            partitura, ruta_mid, tempo=tempo, instrumento=instrumento,
            eventos=eventos, canales=canales,
        )
        generados.append(ruta_mid)

    return generados
