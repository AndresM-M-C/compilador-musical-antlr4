import io
import os
import sys
import threading

from antlr4 import CommonTokenStream, FileStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from bazilio.musica import (
    ErrorBazilio,
    INSTRUMENTO_DEFECTO,
    MAX_CANALES,
    TEMPO_DEFECTO,
    TEMPO_MAX,
    TEMPO_MIN,
    generar_salida,
    nota_a_lilypond,
    nota_a_midi,
    resolver_instrumento,
    valor_nota,
)
from bazilio.parser.BazilioLexer import BazilioLexer
from bazilio.parser.BazilioParser import BazilioParser
from bazilio.parser.BazilioVisitor import BazilioVisitor


class _ListenerErrores(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        raise ErrorBazilio(
            f"Error de sintaxis en la línea {line}, columna {column}: {msg}"
        )


def parsear(flujo):
    """Analiza léxica y sintácticamente un flujo de caracteres Bazilio."""
    lexer = BazilioLexer(flujo)
    lexer.removeErrorListeners()
    lexer.addErrorListener(_ListenerErrores())
    parser = BazilioParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(_ListenerErrores())
    return parser.programa()


def _div_c(a, b):
    """División entera con truncamiento hacia cero, como en C."""
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


class Interprete(BazilioVisitor):
    """Intérprete visitante del árbol sintáctico de Bazilio."""

    def __init__(self, entrada=None, salida=None):
        self.procedimientos = {}
        self.marcos = []
        self.partitura = []
        self.tempo = TEMPO_DEFECTO
        self.canal_actual = 1
        self.canales = {
            1: {
                "clave": "sol",
                "instrumento": INSTRUMENTO_DEFECTO,
                "tiempo": 0,
                "eventos": [],
            }
        }
        self.eventos = []
        self._entrada = entrada if entrada is not None else sys.stdin
        self._tokens_entrada = []
        self._salida = salida if salida is not None else print

    @property
    def instrumento(self):
        return self._canal()["instrumento"]

    def _canal(self, n=None):
        num = self.canal_actual if n is None else n
        if num not in self.canales:
            self.canales[num] = {
                "clave": "sol",
                "instrumento": INSTRUMENTO_DEFECTO,
                "tiempo": 0,
                "eventos": [],
            }
        return self.canales[num]

    @property
    def _vars(self):
        return self.marcos[-1]

    def cargar(self, arbol):
        for proc in arbol.procedimiento():
            nombre = proc.PROC_ID().getText()
            params = [v.getText() for v in proc.VAR()]
            if nombre in self.procedimientos:
                raise ErrorBazilio(
                    f"El procedimiento {nombre} está definido más de una vez."
                )
            if len(set(params)) != len(params):
                raise ErrorBazilio(
                    f"El procedimiento {nombre} repite nombres de parámetros formales."
                )
            self.procedimientos[nombre] = (params, proc.bloque())

    def ejecutar(self, inicio="Main"):
        self._llamar(inicio, [])

    def _llamar(self, nombre, valores):
        if nombre not in self.procedimientos:
            raise ErrorBazilio(
                f"Se llamó al procedimiento {nombre}, que no está definido."
            )
        params, bloque = self.procedimientos[nombre]
        if len(params) != len(valores):
            raise ErrorBazilio(
                f"{nombre} espera {len(params)} parámetro(s) y recibió {len(valores)}."
            )
        self.marcos.append(dict(zip(params, valores)))
        try:
            self.visit(bloque)
        finally:
            self.marcos.pop()

    def visitBloque(self, ctx):
        for instruccion in ctx.instruccion():
            self.visit(instruccion)

    def visitAsignacion(self, ctx):
        valor = self.visit(ctx.expr())
        if isinstance(valor, list):
            valor = list(valor)
        self._vars[ctx.VAR().getText()] = valor

    def visitLectura(self, ctx):
        self._vars[ctx.VAR().getText()] = self._leer_entero()

    def visitEscritura(self, ctx):
        partes = []
        for hijo in list(ctx.getChildren())[1:]:
            if hasattr(hijo, "symbol"):
                partes.append(hijo.getText()[1:-1])
            else:
                partes.append(self._formatear(self.visit(hijo)))
        self._salida(" ".join(partes))

    def visitReproduccion(self, ctx):
        valor = self.visit(ctx.expr())
        canal = self._canal()
        for nota in (valor if isinstance(valor, list) else [valor]):
            nota_a_lilypond(nota)
            canal["eventos"].append({
                "nota": nota,
                "inicio": canal["tiempo"],
                "dur": 1,
            })
            canal["tiempo"] += 1
            self.partitura.append(nota)
            self.eventos.append(("nota", nota))

    def visitInstrumento(self, ctx):
        if ctx.TEXTO() is not None:
            arg = ctx.TEXTO().getText()[1:-1]
        else:
            arg = self._entero(self.visit(ctx.expr()))
        prog = resolver_instrumento(arg)
        self._canal()["instrumento"] = prog
        self.eventos.append(("instrumento", prog))

    def visitTempo(self, ctx):
        bpm = self._entero(self.visit(ctx.expr()))
        if not TEMPO_MIN <= bpm <= TEMPO_MAX:
            raise ErrorBazilio("debe estar entre 20 y 300")
        self.tempo = bpm
        self.eventos.append(("tempo", bpm))

    def visitCanal(self, ctx):
        n = self._entero(self.visit(ctx.expr()))
        if isinstance(n, float) or not 1 <= n <= MAX_CANALES:
            raise ErrorBazilio(f"El canal debe estar entre 1 y {MAX_CANALES}.")
        self.canal_actual = n
        self._canal(n)

    def visitClave(self, ctx):
        clave = ctx.TEXTO().getText()[1:-1].strip().lower()
        if clave not in ("sol", "fa"):
            raise ErrorBazilio('La clave debe ser "sol" o "fa".')
        self._canal()["clave"] = clave

    def visitSilencio(self, ctx):
        self._canal()["tiempo"] += 1

    def visitInvocacion(self, ctx):
        valores = [self.visit(e) for e in ctx.expr()]
        self._llamar(ctx.PROC_ID().getText(), valores)

    def visitCondicional(self, ctx):
        bloques = ctx.bloque()
        if self._verdadero(self.visit(ctx.expr())):
            self.visit(bloques[0])
        elif len(bloques) > 1:
            self.visit(bloques[1])

    def visitIteracion(self, ctx):
        while self._verdadero(self.visit(ctx.expr())):
            self.visit(ctx.bloque())

    def visitEntero(self, ctx):
        return int(ctx.getText())

    def visitNota(self, ctx):
        return valor_nota(ctx.getText())

    def visitVariable(self, ctx):
        return self._vars.get(ctx.getText(), 0)

    def visitParentesis(self, ctx):
        return self.visit(ctx.expr())

    def visitLista(self, ctx):
        elementos = [self.visit(e) for e in ctx.expr()]
        if any(isinstance(e, list) for e in elementos):
            raise ErrorBazilio(
                "Las listas solo pueden contener enteros o notas."
            )
        return elementos

    def visitLongitud(self, ctx):
        valor = self.visit(ctx.expr())
        if not isinstance(valor, list):
            raise ErrorBazilio(
                "El operador # solo se puede aplicar a una lista."
            )
        return len(valor)

    def visitIndice(self, ctx):
        base = self.visit(ctx.expr(0))
        if not isinstance(base, list):
            raise ErrorBazilio(
                "Solo se puede consultar un índice en una lista."
            )
        i = self._entero(self.visit(ctx.expr(1)))
        self._comprobar_indice(ctx.expr(0).getText(), base, i)
        return base[i - 1]

    def visitAgregado(self, ctx):
        nombre = ctx.VAR().getText()
        lista = self._vars.get(nombre, 0)
        if not isinstance(lista, list):
            raise ErrorBazilio(
                f"{nombre} no es una lista: no se puede usar << con ella."
            )
        valor = self.visit(ctx.expr())
        if isinstance(valor, list):
            raise ErrorBazilio(
                "Las listas solo pueden contener enteros o notas."
            )
        lista.append(valor)

    def visitCorta(self, ctx):
        nombre = ctx.VAR().getText()
        lista = self._vars.get(nombre, 0)
        if not isinstance(lista, list):
            raise ErrorBazilio(
                f"{nombre} no es una lista: no se puede usar 8< con ella."
            )
        i = self._entero(self.visit(ctx.expr()))
        self._comprobar_indice(nombre, lista, i)
        del lista[i - 1]

    def visitMulDiv(self, ctx):
        a, b = self._operandos(ctx)
        op = ctx.op.text
        if op == "*":
            return a * b
        if b == 0:
            raise ErrorBazilio("División por cero.")
        q = _div_c(a, b)
        return q if op == "/" else a - b * q

    def visitSumaResta(self, ctx):
        a, b = self._operandos(ctx)
        return a + b if ctx.op.text == "+" else a - b

    def visitRelacional(self, ctx):
        a, b = self._operandos(ctx)
        return int({"<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b}[ctx.op.text])

    def visitIgualdad(self, ctx):
        a, b = self.visit(ctx.expr(0)), self.visit(ctx.expr(1))
        return int((a == b) if ctx.op.text == "=" else (a != b))

    @staticmethod
    def _entero(valor):
        if isinstance(valor, list):
            raise ErrorBazilio(
                "Se esperaba un entero y se encontró una lista."
            )
        if isinstance(valor, float):
            raise ErrorBazilio("no se puede operar con una nota alterada")
        return valor

    def _operandos(self, ctx):
        izquierda = self._entero(self.visit(ctx.expr(0)))
        derecha = self._entero(self.visit(ctx.expr(1)))
        return izquierda, derecha

    @staticmethod
    def _verdadero(valor):
        if isinstance(valor, list):
            raise ErrorBazilio(
                "Una condición debe ser un entero (0 es falso, otro valor es verdadero)."
            )
        if isinstance(valor, float):
            raise ErrorBazilio("no se puede operar con una nota alterada")
        return valor != 0

    @staticmethod
    def _formatear(valor):
        if isinstance(valor, list):
            return "[" + " ".join(str(x) for x in valor) + "]"
        return str(valor)

    @staticmethod
    def _comprobar_indice(nombre, lista, i):
        n = len(lista)
        if not 1 <= i <= n:
            raise ErrorBazilio(
                f"Índice {i} inexistente en {nombre} (la lista tiene {n} elemento(s); los índices van de 1 a {n})."
            )

    def _leer_entero(self):
        while not self._tokens_entrada:
            linea = self._entrada.readline()
            if linea == "":
                raise ErrorBazilio(
                    "Se esperaba un entero en la entrada, pero ya no hay más datos."
                )
            self._tokens_entrada = linea.split()
        token = self._tokens_entrada.pop(0)
        try:
            return int(token)
        except ValueError:
            raise ErrorBazilio(
                f"Se esperaba un entero en la entrada y se leyó «{token}»."
            )


def ejecutar(codigo, entrada=""):
    """Ejecuta código fuente Bazilio y devuelve un dict serializable con notas y salidas."""
    salidas = []
    try:
        arbol = parsear(InputStream(codigo))
        interp = Interprete(entrada=io.StringIO(entrada or ""), salida=salidas.append)
        interp.cargar(arbol)
        interp.ejecutar()
    except ErrorBazilio as e:
        return {
            "ok": False,
            "error": str(e),
            "salida": salidas,
            "tempo": TEMPO_DEFECTO,
            "canales": [],
        }

    canales_activos = [
        {
            "canal": num,
            "clave": c["clave"],
            "instrumento": c["instrumento"],
            "eventos": [
                {
                    "nota": ev["nota"],
                    "midi": nota_a_midi(ev["nota"]),
                    "inicio": ev["inicio"],
                    "dur": ev["dur"],
                }
                for ev in c["eventos"]
            ],
        }
        for num, c in sorted(interp.canales.items())
        if c["eventos"]
    ]
    return {
        "ok": True,
        "salida": salidas,
        "tempo": interp.tempo,
        "instrumento": interp.instrumento,
        "partitura": interp.partitura,
        "eventos": interp.eventos,
        "canales": canales_activos,
    }


def principal(argv):
    """Punto de entrada de línea de comandos para compilar un archivo .bzl."""
    solo_ly = "--solo-ly" in argv
    args = [a for a in argv[1:] if not a.startswith("--")]
    if not args:
        print("Uso: python3 bazilio.py programa.bzl [Procedimiento] [--solo-ly]")
        return 2
    ruta = args[0]
    inicio = args[1] if len(args) > 1 else "Main"
    try:
        arbol = parsear(FileStream(ruta, encoding="utf-8"))
        interprete = Interprete()
        interprete.cargar(arbol)
        interprete.ejecutar(inicio)
        if interprete.partitura:
            base = os.path.splitext(ruta)[0]
            archivos = generar_salida(
                interprete.partitura,
                base,
                solo_ly=solo_ly,
                tempo=interprete.tempo,
                instrumento=interprete.instrumento,
                eventos=interprete.eventos,
                canales=interprete.canales,
            )
            nombres = ", ".join(os.path.basename(a) for a in archivos)
            print("Archivos generados: " + nombres, file=sys.stderr)
    except ErrorBazilio as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except BrokenPipeError:
        return 0
    return 0


def correr_cli():
    """Ejecuta principal() en un hilo con mayor tamaño de pila para recursión profunda."""
    sys.setrecursionlimit(200000)
    threading.stack_size(512 * 1024 * 1024)
    resultado = []
    hilo = threading.Thread(target=lambda: resultado.append(principal(sys.argv)))
    hilo.start()
    hilo.join()
    sys.exit(resultado[0] if resultado else 1)
