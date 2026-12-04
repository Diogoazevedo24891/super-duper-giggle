# Calculadora científica em Python

Calculadora de terminal para avaliar expressões com números reais e resolver equações de segundo grau com raízes reais ou complexas. Pode executar um cálculo diretamente ou usar uma sessão interativa com variáveis e histórico.

## Como começar

Precisa de Python 3.8 ou mais recente. A calculadora usa apenas a biblioteca padrão do Python.

```bash
git clone https://github.com/Diogoazevedo24891/super-duper-giggle.git
cd super-duper-giggle
python3 calculadora.py
```

## Modo interativo

Introduza uma expressão em cada linha. Use ponto decimal e vírgulas para separar os argumentos. As variáveis e o histórico ficam disponíveis durante a sessão. A variável `ans` guarda o último resultado numérico.

```text
> preco = 240
240
> percent(15, preco)
36.0
> preco - ans
204.0
```

| Comando | Ação |
| --- | --- |
| `:ajuda` | Mostra os operadores, as funções e os comandos disponíveis. |
| `:graus` | Usa graus nas funções trigonométricas. |
| `:rad` | Volta ao modo padrão em radianos. |
| `:historico` | Mostra até 50 cálculos da sessão. |
| `:sair` | Termina a sessão. |

## Cálculos diretos

Passe a expressão entre aspas. Use `--graus` para trabalhar em graus.

```bash
python3 calculadora.py "sqrt(81) + comb(5, 2)"  # 19.0
python3 calculadora.py --graus "sin(90)"      # 1.0
python3 calculadora.py "2^8 + log(1000)"      # 259.0
```

## Equações de segundo grau

Use `equacao(a, b, c)` para resolver `ax² + bx + c = 0`. O coeficiente `a` tem de ser diferente de zero.

A calculadora mostra o discriminante `Δ = b² − 4ac` e a fórmula resolvente `x = (−b ± √Δ) / (2a)`. Por exemplo, em `x² − 5x + 6 = 0`, o coeficiente é `b = −5`. Ao substituir na fórmula, fica `−b = −(−5) = 5`.

```bash
python3 calculadora.py "equacao(1, -5, 6)"
```

```text
Fórmula resolvente: x = (−b ± √Δ) / (2a)
Δ = b² − 4ac = (−5)² − 4 × (1) × (6) = 1
−b = −(−5) = 5
2a = 2 × (1) = 2
x = (5 ± √(1)) / (2)
√Δ = √(1) = 1
x = (5 ± 1) / (2)
x₁ = 2, x₂ = 3
```

O programa calcula `√Δ` e substitui-o na fórmula. O símbolo `≈` indica que o valor apresentado para a raiz quadrada foi arredondado. Se `Δ > 0`, há duas raízes reais. Se `Δ = 0`, há uma raiz dupla. Se `Δ < 0`, a raiz quadrada é imaginária e a calculadora apresenta duas raízes complexas. Por exemplo, para `equacao(1, 0, 1)`, o passo da raiz é `√Δ = √(−4) = 2i`.

No modo interativo, pode usar variáveis nos coeficientes. As soluções aparecem no histórico e `ans` continua a guardar o último resultado numérico.

## Operadores e funções

| Categoria | Operadores ou funções |
| --- | --- |
| Aritmética | `+`, `-`, `*`, `/`, `//` (divisão arredondada para baixo), `%` (resto) e `^` ou `**` (potência) |
| Constantes | `pi`, `e`, `tau` |
| Raízes e logaritmos | `sqrt(x)`, `log(x)` (base 10), `ln(x)`, `ln(x, base)`, `exp(x)` |
| Trigonometria | `sin(x)`, `cos(x)`, `tan(x)`, `asin(x)`, `acos(x)`, `atan(x)` |
| Combinatória | `factorial(n)`, `comb(n, k)` |
| Outras funções | `abs(x)`, `round(x, casas)`, `floor(x)`, `ceil(x)`, `hypot(x, y)`, `mean(x, y, ...)`, `percent(taxa, valor)` |

As expressões aceitam parênteses para agrupar operações. Os resultados de ponto flutuante podem apresentar pequenas diferenças de arredondamento.
