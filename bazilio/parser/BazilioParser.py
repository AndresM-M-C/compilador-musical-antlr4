# Generated from Bazilio.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,41,134,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,1,0,4,0,12,8,
        0,11,0,12,0,13,1,0,1,0,1,1,1,1,5,1,20,8,1,10,1,12,1,23,9,1,1,1,1,
        1,1,2,1,2,5,2,29,8,2,10,2,12,2,32,9,2,1,2,1,2,1,3,1,3,1,3,1,3,1,
        3,1,3,1,3,1,3,5,3,44,8,3,10,3,12,3,47,9,3,1,3,1,3,1,3,1,3,1,3,3,
        3,54,8,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,5,3,65,8,3,10,3,12,
        3,68,9,3,1,3,1,3,1,3,1,3,1,3,3,3,75,8,3,1,3,1,3,1,3,1,3,1,3,1,3,
        1,3,1,3,1,3,1,3,1,3,1,3,1,3,3,3,90,8,3,1,4,1,4,1,4,1,4,1,4,1,4,1,
        4,1,4,1,4,5,4,101,8,4,10,4,12,4,104,9,4,1,4,1,4,1,4,1,4,3,4,110,
        8,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,
        1,4,1,4,5,4,129,8,4,10,4,12,4,132,9,4,1,4,0,1,8,5,0,2,4,6,8,0,4,
        1,0,18,20,1,0,16,17,1,0,23,26,1,0,21,22,160,0,11,1,0,0,0,2,17,1,
        0,0,0,4,26,1,0,0,0,6,89,1,0,0,0,8,109,1,0,0,0,10,12,3,2,1,0,11,10,
        1,0,0,0,12,13,1,0,0,0,13,11,1,0,0,0,13,14,1,0,0,0,14,15,1,0,0,0,
        15,16,5,0,0,1,16,1,1,0,0,0,17,21,5,38,0,0,18,20,5,39,0,0,19,18,1,
        0,0,0,20,23,1,0,0,0,21,19,1,0,0,0,21,22,1,0,0,0,22,24,1,0,0,0,23,
        21,1,0,0,0,24,25,3,4,2,0,25,3,1,0,0,0,26,30,5,1,0,0,27,29,3,6,3,
        0,28,27,1,0,0,0,29,32,1,0,0,0,30,28,1,0,0,0,30,31,1,0,0,0,31,33,
        1,0,0,0,32,30,1,0,0,0,33,34,5,2,0,0,34,5,1,0,0,0,35,36,5,39,0,0,
        36,37,5,3,0,0,37,90,3,8,4,0,38,39,5,4,0,0,39,90,5,39,0,0,40,45,5,
        5,0,0,41,44,5,35,0,0,42,44,3,8,4,0,43,41,1,0,0,0,43,42,1,0,0,0,44,
        47,1,0,0,0,45,43,1,0,0,0,45,46,1,0,0,0,46,90,1,0,0,0,47,45,1,0,0,
        0,48,49,5,6,0,0,49,90,3,8,4,0,50,53,5,30,0,0,51,54,5,35,0,0,52,54,
        3,8,4,0,53,51,1,0,0,0,53,52,1,0,0,0,54,90,1,0,0,0,55,56,5,31,0,0,
        56,90,3,8,4,0,57,58,5,32,0,0,58,90,3,8,4,0,59,60,5,33,0,0,60,90,
        5,35,0,0,61,90,5,34,0,0,62,66,5,38,0,0,63,65,3,8,4,0,64,63,1,0,0,
        0,65,68,1,0,0,0,66,64,1,0,0,0,66,67,1,0,0,0,67,90,1,0,0,0,68,66,
        1,0,0,0,69,70,5,27,0,0,70,71,3,8,4,0,71,74,3,4,2,0,72,73,5,28,0,
        0,73,75,3,4,2,0,74,72,1,0,0,0,74,75,1,0,0,0,75,90,1,0,0,0,76,77,
        5,29,0,0,77,78,3,8,4,0,78,79,3,4,2,0,79,90,1,0,0,0,80,81,5,39,0,
        0,81,82,5,7,0,0,82,90,3,8,4,0,83,84,5,8,0,0,84,85,5,39,0,0,85,86,
        5,10,0,0,86,87,3,8,4,0,87,88,5,11,0,0,88,90,1,0,0,0,89,35,1,0,0,
        0,89,38,1,0,0,0,89,40,1,0,0,0,89,48,1,0,0,0,89,50,1,0,0,0,89,55,
        1,0,0,0,89,57,1,0,0,0,89,59,1,0,0,0,89,61,1,0,0,0,89,62,1,0,0,0,
        89,69,1,0,0,0,89,76,1,0,0,0,89,80,1,0,0,0,89,83,1,0,0,0,90,7,1,0,
        0,0,91,92,6,4,-1,0,92,93,5,9,0,0,93,110,3,8,4,10,94,95,5,12,0,0,
        95,96,3,8,4,0,96,97,5,13,0,0,97,110,1,0,0,0,98,102,5,14,0,0,99,101,
        3,8,4,0,100,99,1,0,0,0,101,104,1,0,0,0,102,100,1,0,0,0,102,103,1,
        0,0,0,103,105,1,0,0,0,104,102,1,0,0,0,105,110,5,15,0,0,106,110,5,
        36,0,0,107,110,5,37,0,0,108,110,5,39,0,0,109,91,1,0,0,0,109,94,1,
        0,0,0,109,98,1,0,0,0,109,106,1,0,0,0,109,107,1,0,0,0,109,108,1,0,
        0,0,110,130,1,0,0,0,111,112,10,9,0,0,112,113,7,0,0,0,113,129,3,8,
        4,10,114,115,10,8,0,0,115,116,7,1,0,0,116,129,3,8,4,9,117,118,10,
        7,0,0,118,119,7,2,0,0,119,129,3,8,4,8,120,121,10,6,0,0,121,122,7,
        3,0,0,122,129,3,8,4,7,123,124,10,11,0,0,124,125,5,10,0,0,125,126,
        3,8,4,0,126,127,5,11,0,0,127,129,1,0,0,0,128,111,1,0,0,0,128,114,
        1,0,0,0,128,117,1,0,0,0,128,120,1,0,0,0,128,123,1,0,0,0,129,132,
        1,0,0,0,130,128,1,0,0,0,130,131,1,0,0,0,131,9,1,0,0,0,132,130,1,
        0,0,0,13,13,21,30,43,45,53,66,74,89,102,109,128,130
    ]

class BazilioParser ( Parser ):

    grammarFileName = "Bazilio.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'|:'", "':|'", "'<-'", "'<?>'", "'<w>'", 
                     "<INVALID>", "'<<'", "'8<'", "'#'", "'['", "']'", "'('", 
                     "')'", "'{'", "'}'", "'+'", "'-'", "'*'", "'/'", "'%'", 
                     "'='", "'/='", "'<'", "'>'", "'<='", "'>='", "'if'", 
                     "'else'", "'while'", "'instrumento'", "'tempo'", "'canal'", 
                     "'clave'", "'silencio'" ]

    symbolicNames = [ "<INVALID>", "INICIO", "FIN", "ASIGNA", "LEE", "ESCRIBE", 
                      "TOCA", "AGREGA", "CORTA", "LONG", "L_CORCHETE", "R_CORCHETE", 
                      "L_PARENTESIS", "R_PARENTESIS", "L_LLAVE", "R_LLAVE", 
                      "MAS", "MENOS", "POR", "ENTRE", "MODULO", "IGUAL", 
                      "DISTINTO", "MENOR", "MAYOR", "MENORIGUAL", "MAYORIGUAL", 
                      "SI", "SINO", "MIENTRAS", "INSTRUMENTO", "TEMPO", 
                      "CANAL", "CLAVE", "SILENCIO", "TEXTO", "ENTERO", "NOTA", 
                      "PROC_ID", "VAR", "COMENTARIO", "ESPACIOS" ]

    RULE_programa = 0
    RULE_procedimiento = 1
    RULE_bloque = 2
    RULE_instruccion = 3
    RULE_expr = 4

    ruleNames =  [ "programa", "procedimiento", "bloque", "instruccion", 
                   "expr" ]

    EOF = Token.EOF
    INICIO=1
    FIN=2
    ASIGNA=3
    LEE=4
    ESCRIBE=5
    TOCA=6
    AGREGA=7
    CORTA=8
    LONG=9
    L_CORCHETE=10
    R_CORCHETE=11
    L_PARENTESIS=12
    R_PARENTESIS=13
    L_LLAVE=14
    R_LLAVE=15
    MAS=16
    MENOS=17
    POR=18
    ENTRE=19
    MODULO=20
    IGUAL=21
    DISTINTO=22
    MENOR=23
    MAYOR=24
    MENORIGUAL=25
    MAYORIGUAL=26
    SI=27
    SINO=28
    MIENTRAS=29
    INSTRUMENTO=30
    TEMPO=31
    CANAL=32
    CLAVE=33
    SILENCIO=34
    TEXTO=35
    ENTERO=36
    NOTA=37
    PROC_ID=38
    VAR=39
    COMENTARIO=40
    ESPACIOS=41

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(BazilioParser.EOF, 0)

        def procedimiento(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.ProcedimientoContext)
            else:
                return self.getTypedRuleContext(BazilioParser.ProcedimientoContext,i)


        def getRuleIndex(self):
            return BazilioParser.RULE_programa

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrograma" ):
                listener.enterPrograma(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrograma" ):
                listener.exitPrograma(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrograma" ):
                return visitor.visitPrograma(self)
            else:
                return visitor.visitChildren(self)




    def programa(self):

        localctx = BazilioParser.ProgramaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_programa)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 11 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 10
                self.procedimiento()
                self.state = 13 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==38):
                    break

            self.state = 15
            self.match(BazilioParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProcedimientoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PROC_ID(self):
            return self.getToken(BazilioParser.PROC_ID, 0)

        def bloque(self):
            return self.getTypedRuleContext(BazilioParser.BloqueContext,0)


        def VAR(self, i:int=None):
            if i is None:
                return self.getTokens(BazilioParser.VAR)
            else:
                return self.getToken(BazilioParser.VAR, i)

        def getRuleIndex(self):
            return BazilioParser.RULE_procedimiento

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProcedimiento" ):
                listener.enterProcedimiento(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProcedimiento" ):
                listener.exitProcedimiento(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProcedimiento" ):
                return visitor.visitProcedimiento(self)
            else:
                return visitor.visitChildren(self)




    def procedimiento(self):

        localctx = BazilioParser.ProcedimientoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_procedimiento)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 17
            self.match(BazilioParser.PROC_ID)
            self.state = 21
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==39:
                self.state = 18
                self.match(BazilioParser.VAR)
                self.state = 23
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 24
            self.bloque()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BloqueContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def INICIO(self):
            return self.getToken(BazilioParser.INICIO, 0)

        def FIN(self):
            return self.getToken(BazilioParser.FIN, 0)

        def instruccion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.InstruccionContext)
            else:
                return self.getTypedRuleContext(BazilioParser.InstruccionContext,i)


        def getRuleIndex(self):
            return BazilioParser.RULE_bloque

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBloque" ):
                listener.enterBloque(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBloque" ):
                listener.exitBloque(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBloque" ):
                return visitor.visitBloque(self)
            else:
                return visitor.visitChildren(self)




    def bloque(self):

        localctx = BazilioParser.BloqueContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_bloque)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 26
            self.match(BazilioParser.INICIO)
            self.state = 30
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 858590806384) != 0):
                self.state = 27
                self.instruccion()
                self.state = 32
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 33
            self.match(BazilioParser.FIN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstruccionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BazilioParser.RULE_instruccion

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class InstrumentoContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INSTRUMENTO(self):
            return self.getToken(BazilioParser.INSTRUMENTO, 0)
        def TEXTO(self):
            return self.getToken(BazilioParser.TEXTO, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInstrumento" ):
                listener.enterInstrumento(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInstrumento" ):
                listener.exitInstrumento(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInstrumento" ):
                return visitor.visitInstrumento(self)
            else:
                return visitor.visitChildren(self)


    class IteracionContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def MIENTRAS(self):
            return self.getToken(BazilioParser.MIENTRAS, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)

        def bloque(self):
            return self.getTypedRuleContext(BazilioParser.BloqueContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIteracion" ):
                listener.enterIteracion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIteracion" ):
                listener.exitIteracion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIteracion" ):
                return visitor.visitIteracion(self)
            else:
                return visitor.visitChildren(self)


    class ClaveContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CLAVE(self):
            return self.getToken(BazilioParser.CLAVE, 0)
        def TEXTO(self):
            return self.getToken(BazilioParser.TEXTO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterClave" ):
                listener.enterClave(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitClave" ):
                listener.exitClave(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitClave" ):
                return visitor.visitClave(self)
            else:
                return visitor.visitChildren(self)


    class LecturaContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LEE(self):
            return self.getToken(BazilioParser.LEE, 0)
        def VAR(self):
            return self.getToken(BazilioParser.VAR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLectura" ):
                listener.enterLectura(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLectura" ):
                listener.exitLectura(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLectura" ):
                return visitor.visitLectura(self)
            else:
                return visitor.visitChildren(self)


    class CanalContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CANAL(self):
            return self.getToken(BazilioParser.CANAL, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCanal" ):
                listener.enterCanal(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCanal" ):
                listener.exitCanal(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCanal" ):
                return visitor.visitCanal(self)
            else:
                return visitor.visitChildren(self)


    class AgregadoContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def VAR(self):
            return self.getToken(BazilioParser.VAR, 0)
        def AGREGA(self):
            return self.getToken(BazilioParser.AGREGA, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAgregado" ):
                listener.enterAgregado(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAgregado" ):
                listener.exitAgregado(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAgregado" ):
                return visitor.visitAgregado(self)
            else:
                return visitor.visitChildren(self)


    class ReproduccionContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def TOCA(self):
            return self.getToken(BazilioParser.TOCA, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReproduccion" ):
                listener.enterReproduccion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReproduccion" ):
                listener.exitReproduccion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReproduccion" ):
                return visitor.visitReproduccion(self)
            else:
                return visitor.visitChildren(self)


    class InvocacionContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def PROC_ID(self):
            return self.getToken(BazilioParser.PROC_ID, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.ExprContext)
            else:
                return self.getTypedRuleContext(BazilioParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInvocacion" ):
                listener.enterInvocacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInvocacion" ):
                listener.exitInvocacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInvocacion" ):
                return visitor.visitInvocacion(self)
            else:
                return visitor.visitChildren(self)


    class AsignacionContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def VAR(self):
            return self.getToken(BazilioParser.VAR, 0)
        def ASIGNA(self):
            return self.getToken(BazilioParser.ASIGNA, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAsignacion" ):
                listener.enterAsignacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAsignacion" ):
                listener.exitAsignacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAsignacion" ):
                return visitor.visitAsignacion(self)
            else:
                return visitor.visitChildren(self)


    class CorteContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def CORTA(self):
            return self.getToken(BazilioParser.CORTA, 0)
        def VAR(self):
            return self.getToken(BazilioParser.VAR, 0)
        def L_CORCHETE(self):
            return self.getToken(BazilioParser.L_CORCHETE, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)

        def R_CORCHETE(self):
            return self.getToken(BazilioParser.R_CORCHETE, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCorte" ):
                listener.enterCorte(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCorte" ):
                listener.exitCorte(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCorte" ):
                return visitor.visitCorte(self)
            else:
                return visitor.visitChildren(self)


    class EscrituraContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ESCRIBE(self):
            return self.getToken(BazilioParser.ESCRIBE, 0)
        def TEXTO(self, i:int=None):
            if i is None:
                return self.getTokens(BazilioParser.TEXTO)
            else:
                return self.getToken(BazilioParser.TEXTO, i)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.ExprContext)
            else:
                return self.getTypedRuleContext(BazilioParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEscritura" ):
                listener.enterEscritura(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEscritura" ):
                listener.exitEscritura(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEscritura" ):
                return visitor.visitEscritura(self)
            else:
                return visitor.visitChildren(self)


    class TempoContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def TEMPO(self):
            return self.getToken(BazilioParser.TEMPO, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTempo" ):
                listener.enterTempo(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTempo" ):
                listener.exitTempo(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTempo" ):
                return visitor.visitTempo(self)
            else:
                return visitor.visitChildren(self)


    class SilencioContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SILENCIO(self):
            return self.getToken(BazilioParser.SILENCIO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSilencio" ):
                listener.enterSilencio(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSilencio" ):
                listener.exitSilencio(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSilencio" ):
                return visitor.visitSilencio(self)
            else:
                return visitor.visitChildren(self)


    class CondicionalContext(InstruccionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.InstruccionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def SI(self):
            return self.getToken(BazilioParser.SI, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)

        def bloque(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.BloqueContext)
            else:
                return self.getTypedRuleContext(BazilioParser.BloqueContext,i)

        def SINO(self):
            return self.getToken(BazilioParser.SINO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCondicional" ):
                listener.enterCondicional(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCondicional" ):
                listener.exitCondicional(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCondicional" ):
                return visitor.visitCondicional(self)
            else:
                return visitor.visitChildren(self)



    def instruccion(self):

        localctx = BazilioParser.InstruccionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_instruccion)
        self._la = 0 # Token type
        try:
            self.state = 89
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,8,self._ctx)
            if la_ == 1:
                localctx = BazilioParser.AsignacionContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 35
                self.match(BazilioParser.VAR)
                self.state = 36
                self.match(BazilioParser.ASIGNA)
                self.state = 37
                self.expr(0)
                pass

            elif la_ == 2:
                localctx = BazilioParser.LecturaContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 38
                self.match(BazilioParser.LEE)
                self.state = 39
                self.match(BazilioParser.VAR)
                pass

            elif la_ == 3:
                localctx = BazilioParser.EscrituraContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 40
                self.match(BazilioParser.ESCRIBE)
                self.state = 45
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,4,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 43
                        self._errHandler.sync(self)
                        token = self._input.LA(1)
                        if token in [35]:
                            self.state = 41
                            self.match(BazilioParser.TEXTO)
                            pass
                        elif token in [9, 12, 14, 36, 37, 39]:
                            self.state = 42
                            self.expr(0)
                            pass
                        else:
                            raise NoViableAltException(self)
                 
                    self.state = 47
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,4,self._ctx)

                pass

            elif la_ == 4:
                localctx = BazilioParser.ReproduccionContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 48
                self.match(BazilioParser.TOCA)
                self.state = 49
                self.expr(0)
                pass

            elif la_ == 5:
                localctx = BazilioParser.InstrumentoContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 50
                self.match(BazilioParser.INSTRUMENTO)
                self.state = 53
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [35]:
                    self.state = 51
                    self.match(BazilioParser.TEXTO)
                    pass
                elif token in [9, 12, 14, 36, 37, 39]:
                    self.state = 52
                    self.expr(0)
                    pass
                else:
                    raise NoViableAltException(self)

                pass

            elif la_ == 6:
                localctx = BazilioParser.TempoContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 55
                self.match(BazilioParser.TEMPO)
                self.state = 56
                self.expr(0)
                pass

            elif la_ == 7:
                localctx = BazilioParser.CanalContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 57
                self.match(BazilioParser.CANAL)
                self.state = 58
                self.expr(0)
                pass

            elif la_ == 8:
                localctx = BazilioParser.ClaveContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 59
                self.match(BazilioParser.CLAVE)
                self.state = 60
                self.match(BazilioParser.TEXTO)
                pass

            elif la_ == 9:
                localctx = BazilioParser.SilencioContext(self, localctx)
                self.enterOuterAlt(localctx, 9)
                self.state = 61
                self.match(BazilioParser.SILENCIO)
                pass

            elif la_ == 10:
                localctx = BazilioParser.InvocacionContext(self, localctx)
                self.enterOuterAlt(localctx, 10)
                self.state = 62
                self.match(BazilioParser.PROC_ID)
                self.state = 66
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
                while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                    if _alt==1:
                        self.state = 63
                        self.expr(0) 
                    self.state = 68
                    self._errHandler.sync(self)
                    _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

                pass

            elif la_ == 11:
                localctx = BazilioParser.CondicionalContext(self, localctx)
                self.enterOuterAlt(localctx, 11)
                self.state = 69
                self.match(BazilioParser.SI)
                self.state = 70
                self.expr(0)
                self.state = 71
                self.bloque()
                self.state = 74
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==28:
                    self.state = 72
                    self.match(BazilioParser.SINO)
                    self.state = 73
                    self.bloque()


                pass

            elif la_ == 12:
                localctx = BazilioParser.IteracionContext(self, localctx)
                self.enterOuterAlt(localctx, 12)
                self.state = 76
                self.match(BazilioParser.MIENTRAS)
                self.state = 77
                self.expr(0)
                self.state = 78
                self.bloque()
                pass

            elif la_ == 13:
                localctx = BazilioParser.AgregadoContext(self, localctx)
                self.enterOuterAlt(localctx, 13)
                self.state = 80
                self.match(BazilioParser.VAR)
                self.state = 81
                self.match(BazilioParser.AGREGA)
                self.state = 82
                self.expr(0)
                pass

            elif la_ == 14:
                localctx = BazilioParser.CorteContext(self, localctx)
                self.enterOuterAlt(localctx, 14)
                self.state = 83
                self.match(BazilioParser.CORTA)
                self.state = 84
                self.match(BazilioParser.VAR)
                self.state = 85
                self.match(BazilioParser.L_CORCHETE)
                self.state = 86
                self.expr(0)
                self.state = 87
                self.match(BazilioParser.R_CORCHETE)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return BazilioParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class IndiceContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.ExprContext)
            else:
                return self.getTypedRuleContext(BazilioParser.ExprContext,i)

        def L_CORCHETE(self):
            return self.getToken(BazilioParser.L_CORCHETE, 0)
        def R_CORCHETE(self):
            return self.getToken(BazilioParser.R_CORCHETE, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIndice" ):
                listener.enterIndice(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIndice" ):
                listener.exitIndice(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIndice" ):
                return visitor.visitIndice(self)
            else:
                return visitor.visitChildren(self)


    class ListaContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def L_LLAVE(self):
            return self.getToken(BazilioParser.L_LLAVE, 0)
        def R_LLAVE(self):
            return self.getToken(BazilioParser.R_LLAVE, 0)
        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.ExprContext)
            else:
                return self.getTypedRuleContext(BazilioParser.ExprContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLista" ):
                listener.enterLista(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLista" ):
                listener.exitLista(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLista" ):
                return visitor.visitLista(self)
            else:
                return visitor.visitChildren(self)


    class VariableContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def VAR(self):
            return self.getToken(BazilioParser.VAR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVariable" ):
                listener.enterVariable(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVariable" ):
                listener.exitVariable(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVariable" ):
                return visitor.visitVariable(self)
            else:
                return visitor.visitChildren(self)


    class RelacionalContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.ExprContext)
            else:
                return self.getTypedRuleContext(BazilioParser.ExprContext,i)

        def MENOR(self):
            return self.getToken(BazilioParser.MENOR, 0)
        def MAYOR(self):
            return self.getToken(BazilioParser.MAYOR, 0)
        def MENORIGUAL(self):
            return self.getToken(BazilioParser.MENORIGUAL, 0)
        def MAYORIGUAL(self):
            return self.getToken(BazilioParser.MAYORIGUAL, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRelacional" ):
                listener.enterRelacional(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRelacional" ):
                listener.exitRelacional(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelacional" ):
                return visitor.visitRelacional(self)
            else:
                return visitor.visitChildren(self)


    class EnteroContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ENTERO(self):
            return self.getToken(BazilioParser.ENTERO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEntero" ):
                listener.enterEntero(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEntero" ):
                listener.exitEntero(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEntero" ):
                return visitor.visitEntero(self)
            else:
                return visitor.visitChildren(self)


    class MulDivContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.ExprContext)
            else:
                return self.getTypedRuleContext(BazilioParser.ExprContext,i)

        def POR(self):
            return self.getToken(BazilioParser.POR, 0)
        def ENTRE(self):
            return self.getToken(BazilioParser.ENTRE, 0)
        def MODULO(self):
            return self.getToken(BazilioParser.MODULO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMulDiv" ):
                listener.enterMulDiv(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMulDiv" ):
                listener.exitMulDiv(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulDiv" ):
                return visitor.visitMulDiv(self)
            else:
                return visitor.visitChildren(self)


    class ParentesisContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def L_PARENTESIS(self):
            return self.getToken(BazilioParser.L_PARENTESIS, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)

        def R_PARENTESIS(self):
            return self.getToken(BazilioParser.R_PARENTESIS, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParentesis" ):
                listener.enterParentesis(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParentesis" ):
                listener.exitParentesis(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParentesis" ):
                return visitor.visitParentesis(self)
            else:
                return visitor.visitChildren(self)


    class LongitudContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LONG(self):
            return self.getToken(BazilioParser.LONG, 0)
        def expr(self):
            return self.getTypedRuleContext(BazilioParser.ExprContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLongitud" ):
                listener.enterLongitud(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLongitud" ):
                listener.exitLongitud(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLongitud" ):
                return visitor.visitLongitud(self)
            else:
                return visitor.visitChildren(self)


    class NotaContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NOTA(self):
            return self.getToken(BazilioParser.NOTA, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNota" ):
                listener.enterNota(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNota" ):
                listener.exitNota(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNota" ):
                return visitor.visitNota(self)
            else:
                return visitor.visitChildren(self)


    class IgualdadContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.ExprContext)
            else:
                return self.getTypedRuleContext(BazilioParser.ExprContext,i)

        def IGUAL(self):
            return self.getToken(BazilioParser.IGUAL, 0)
        def DISTINTO(self):
            return self.getToken(BazilioParser.DISTINTO, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIgualdad" ):
                listener.enterIgualdad(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIgualdad" ):
                listener.exitIgualdad(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIgualdad" ):
                return visitor.visitIgualdad(self)
            else:
                return visitor.visitChildren(self)


    class SumaRestaContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a BazilioParser.ExprContext
            super().__init__(parser)
            self.op = None # Token
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(BazilioParser.ExprContext)
            else:
                return self.getTypedRuleContext(BazilioParser.ExprContext,i)

        def MAS(self):
            return self.getToken(BazilioParser.MAS, 0)
        def MENOS(self):
            return self.getToken(BazilioParser.MENOS, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSumaResta" ):
                listener.enterSumaResta(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSumaResta" ):
                listener.exitSumaResta(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSumaResta" ):
                return visitor.visitSumaResta(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = BazilioParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 8
        self.enterRecursionRule(localctx, 8, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 109
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [9]:
                localctx = BazilioParser.LongitudContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 92
                self.match(BazilioParser.LONG)
                self.state = 93
                self.expr(10)
                pass
            elif token in [12]:
                localctx = BazilioParser.ParentesisContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 94
                self.match(BazilioParser.L_PARENTESIS)
                self.state = 95
                self.expr(0)
                self.state = 96
                self.match(BazilioParser.R_PARENTESIS)
                pass
            elif token in [14]:
                localctx = BazilioParser.ListaContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 98
                self.match(BazilioParser.L_LLAVE)
                self.state = 102
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while (((_la) & ~0x3f) == 0 and ((1 << _la) & 755914265088) != 0):
                    self.state = 99
                    self.expr(0)
                    self.state = 104
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 105
                self.match(BazilioParser.R_LLAVE)
                pass
            elif token in [36]:
                localctx = BazilioParser.EnteroContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 106
                self.match(BazilioParser.ENTERO)
                pass
            elif token in [37]:
                localctx = BazilioParser.NotaContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 107
                self.match(BazilioParser.NOTA)
                pass
            elif token in [39]:
                localctx = BazilioParser.VariableContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 108
                self.match(BazilioParser.VAR)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 130
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,12,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 128
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,11,self._ctx)
                    if la_ == 1:
                        localctx = BazilioParser.MulDivContext(self, BazilioParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 111
                        if not self.precpred(self._ctx, 9):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 9)")
                        self.state = 112
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 1835008) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 113
                        self.expr(10)
                        pass

                    elif la_ == 2:
                        localctx = BazilioParser.SumaRestaContext(self, BazilioParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 114
                        if not self.precpred(self._ctx, 8):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 8)")
                        self.state = 115
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==16 or _la==17):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 116
                        self.expr(9)
                        pass

                    elif la_ == 3:
                        localctx = BazilioParser.RelacionalContext(self, BazilioParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 117
                        if not self.precpred(self._ctx, 7):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 7)")
                        self.state = 118
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 125829120) != 0)):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 119
                        self.expr(8)
                        pass

                    elif la_ == 4:
                        localctx = BazilioParser.IgualdadContext(self, BazilioParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 120
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 121
                        localctx.op = self._input.LT(1)
                        _la = self._input.LA(1)
                        if not(_la==21 or _la==22):
                            localctx.op = self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 122
                        self.expr(7)
                        pass

                    elif la_ == 5:
                        localctx = BazilioParser.IndiceContext(self, BazilioParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 123
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 124
                        self.match(BazilioParser.L_CORCHETE)
                        self.state = 125
                        self.expr(0)
                        self.state = 126
                        self.match(BazilioParser.R_CORCHETE)
                        pass

             
                self.state = 132
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,12,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[4] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 9)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 8)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 7)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 6)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 11)
         




