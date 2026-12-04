"""Calculadora científica de terminal com resultados reais."""

import argparse
import ast
import math
import operator
import sys
from collections import deque


CONSTANTES = {"pi": math.pi, "e": math.e, "tau": math.tau}
OPERACOES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
FUNCOES = {
    "sqrt": math.sqrt,
    "log": math.log10,
    "ln": math.log,
    "exp": math.exp,
    "abs": abs,
    "round": round,
    "floor": math.floor,
    "ceil": math.ceil,
    "mean": lambda *valores: math.fsum(valores) / len(valores),
    "hypot": math.hypot,
    "percent": lambda taxa, valor: (taxa / 100) * valor,
}
TRIGONOMETRIA = {"sin": math.sin, "cos": math.cos, "tan": math.tan}
TRIGONOMETRIA_INVERSA = {"asin": math.asin, "acos": math.acos, "atan": math.atan}
COMBINATORIA = {"factorial": math.factorial, "comb": math.comb}

AJUDA = """Operadores   +  -  *  /  //  % (resto)  ^ ou ** (potência)
Constantes   pi, e, tau   |   ans guarda o último resultado
Funções      sqrt(x), log(x) na base 10, ln(x[, base]), exp(x)
             sin(x), cos(x), tan(x), asin(x), acos(x), atan(x)
             factorial(n), comb(n, k), hypot(x, y), mean(x, y, ...)
             percent(taxa, valor), abs(x), round(x[, casas]), floor(x), ceil(x)
Variáveis    x = 12.5   (use ponto decimal e vírgula entre argumentos)
Comandos     :graus, :rad, :historico, :ajuda, :sair"""


class Calculadora:
    def __init__(self, graus=False):
        self.graus = graus
        self.valores = CONSTANTES.copy()
        self.historico = deque(maxlen=50)

    def calcular(self, expressao):
        expressao = expressao.strip()
        if len(expressao) > 1024:
            raise ValueError("A expressão é demasiado longa.")
        instrucoes = ast.parse(expressao.replace("^", "**")).body
        if len(instrucoes) != 1:
            raise ValueError("Introduza uma expressão ou atribuição.")
        instrucao = instrucoes[0]
        if isinstance(instrucao, ast.Expr):
            resultado = self._avaliar(instrucao.value)
        elif (
            isinstance(instrucao, ast.Assign)
            and len(instrucao.targets) == 1
            and isinstance(instrucao.targets[0], ast.Name)
        ):
            nome = instrucao.targets[0].id
            if nome in CONSTANTES or nome == "ans" or any(
                nome in grupo
                for grupo in (FUNCOES, TRIGONOMETRIA, TRIGONOMETRIA_INVERSA, COMBINATORIA)
            ):
                raise ValueError(f"O nome {nome} está reservado.")
            resultado = self._avaliar(instrucao.value)
            self.valores[nome] = resultado
        else:
            raise ValueError("Introduza uma expressão ou uma atribuição como x = 2.")

        self.valores["ans"] = resultado
        self.historico.append((expressao, resultado))
        return resultado

    def _avaliar(self, no):
        resultado = self._resolver(no)
        if type(resultado) is int:
            if resultado.bit_length() > 4096:
                raise ValueError("O resultado inteiro excede 4096 bits.")
        elif type(resultado) is not float or not math.isfinite(resultado):
            raise ValueError("O resultado tem de ser um número real finito.")
        return resultado

    def _resolver(self, no):
        if isinstance(no, ast.Constant):
            return no.value
        if isinstance(no, ast.Name):
            if no.id not in self.valores:
                raise ValueError(f"Variável desconhecida: {no.id}")
            return self.valores[no.id]
        if isinstance(no, ast.UnaryOp):
            if isinstance(no.op, ast.UAdd):
                return +self._avaliar(no.operand)
            if isinstance(no.op, ast.USub):
                return -self._avaliar(no.operand)
        if isinstance(no, ast.BinOp) and type(no.op) in OPERACOES:
            esquerda = self._avaliar(no.left)
            direita = self._avaliar(no.right)
            if isinstance(no.op, ast.Pow) and abs(direita) > 4096:
                raise ValueError("O expoente tem de estar entre -4096 e 4096.")
            return OPERACOES[type(no.op)](esquerda, direita)
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and not no.keywords:
            return self._chamar(no.func.id, [self._avaliar(arg) for arg in no.args])
        raise ValueError("A expressão contém uma operação não suportada.")

    def _chamar(self, nome, argumentos):
        if nome in FUNCOES:
            return FUNCOES[nome](*argumentos)
        if nome in COMBINATORIA:
            if argumentos and argumentos[0] > 4096:
                raise ValueError("O primeiro argumento da função deve ser no máximo 4096.")
            return COMBINATORIA[nome](*argumentos)
        if nome in TRIGONOMETRIA or nome in TRIGONOMETRIA_INVERSA:
            if len(argumentos) != 1:
                raise ValueError(f"{nome} requer um argumento.")
            angulo = argumentos[0]
            if nome in TRIGONOMETRIA:
                return TRIGONOMETRIA[nome](math.radians(angulo) if self.graus else angulo)
            resultado = TRIGONOMETRIA_INVERSA[nome](angulo)
            return math.degrees(resultado) if self.graus else resultado
        raise ValueError(f"Função desconhecida: {nome}")


def mostrar_calculo(calculadora, expressao):
    try:
        print(calculadora.calcular(expressao))
    except SyntaxError:
        print("Erro: expressão inválida.", file=sys.stderr)
    except ZeroDivisionError:
        print("Erro: divisão por zero.", file=sys.stderr)
    except OverflowError:
        print("Erro: o valor excede o intervalo suportado.", file=sys.stderr)
    except RecursionError:
        print("Erro: a expressão tem demasiados níveis.", file=sys.stderr)
    except (TypeError, ValueError) as erro:
        detalhe = "argumento fora do domínio da função" if str(erro) == "math domain error" else erro
        print(f"Erro: {detalhe}", file=sys.stderr)
    else:
        return 0
    return 1


def interativo(calculadora):
    print("Calculadora científica. Escreva :ajuda para ver os comandos.")
    while True:
        try:
            linha = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if not linha:
            continue
        if linha == ":sair":
            return
        if linha == ":ajuda":
            print(AJUDA)
        elif linha == ":historico":
            for expressao, resultado in calculadora.historico:
                print(f"{expressao} → {resultado}")
            if not calculadora.historico:
                print("Histórico vazio.")
        elif linha in (":graus", ":rad"):
            calculadora.graus = linha == ":graus"
            print("Modo de ângulos em graus." if calculadora.graus else "Modo de ângulos em radianos.")
        else:
            mostrar_calculo(calculadora, linha)


def main():
    parser = argparse.ArgumentParser(
        description="Calculadora científica de terminal.",
        epilog=AJUDA,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--graus", action="store_true", help="usa graus em funções trigonométricas")
    parser.add_argument("expressao", nargs="?", help="expressão a calcular")
    args = parser.parse_args()
    calculadora = Calculadora(graus=args.graus)
    if args.expressao is not None:
        return mostrar_calculo(calculadora, args.expressao)
    interativo(calculadora)
    return 0


if __name__ == "__main__":
    sys.exit(main())
