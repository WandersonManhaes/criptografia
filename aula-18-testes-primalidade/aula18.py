"""Aula 18 - Testes de primalidade de Fermat e de Miller-Rabin: confere os exemplos e as questões e gera as figuras."""

import math
from pathlib import Path

import matplotlib.pyplot as plt


def confere(nome, obtido, esperado=True):
    """Mostra o resultado e interrompe se ele não coincidir com o do texto."""
    if isinstance(obtido, float) or isinstance(esperado, float):
        ok = abs(obtido - esperado) <= 1e-9 * max(1, abs(esperado))
    else:
        ok = obtido == esperado
    print(f"{nome}: {'ok' if esperado is True else esperado}")
    assert ok, f"{nome}: obtido {obtido}, esperado {esperado}"


def primo(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def lista(n, b):
    """Termos b^d, b^(2d), ..., b^(2^(s-1) d) módulo n, com n - 1 = 2^s d."""
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    return [pow(b, 2**i * d, n) for i in range(s)]


def passa(n, b):
    termos = lista(n, b)
    return termos[0] == 1 or n - 1 in termos


print("--- Teoria e exemplos ---")
pseudo = [n for n in range(3, 3000, 2) if not primo(n) and pow(2, n - 1, n) == 1]
confere("pseudoprimos na base 2", pseudo[:8], [341, 561, 645, 1105, 1387, 1729, 1905, 2047])
confere("até 1000", (sum(n < 1000 for n in pseudo), sum(primo(n) for n in range(1000))), (3, 168))
confere("3^340 mod 341", pow(3, 340, 341), 56)
carmichael = [n for n in range(3, 10000, 2) if not primo(n) and all(pow(b, n - 1, n) == 1 for b in range(2, n) if math.gcd(b, n) == 1)]
confere("Carmichael até 10 mil", carmichael, [561, 1105, 1729, 2465, 2821, 6601, 8911])
confere("561", (lista(561, 2), passa(561, 2), 67 * 67 % 561), ([263, 166, 67, 1], False, 1))
confere("Teorema 1", all(passa(p, b) for p in range(3, 300) if primo(p) for b in range(1, p)))
confere("menor pseudoprimo forte na base 2", next(n for n in range(3, 5000, 2) if not primo(n) and passa(n, 2)), 2047)
comp = [n for n in range(9, 1000, 2) if not primo(n)]
fracao = {n: sum(passa(n, b) for b in range(1, n)) / (n - 1) for n in comp}
confere("no máximo 1/4", max(fracao.values()) <= 0.25)
confere("4^-40", 4.0**-40 < 1e-24)
confere("1", pow(2, 14, 15), 4)
confere("2", pow(4, 14, 15), 1)
confere("3", (2**10 % 341, pow(2, 340, 341)), (1, 1))
confere("4", (lista(41, 3), passa(41, 3)), ([38, 9, 40], True))
confere("5", (lista(341, 2), passa(341, 2)), ([32, 1], False))
confere("6", (math.gcd(31, 341), math.gcd(33, 341)), (31, 11))
confere("7", next(k for k in range(100) if 4.0**-k < 1e-9), 15)

print("\n--- Questões ---")
confere("2", (2**3 * 7, 2**5 * 3, 2**6 * 27), (56, 96, 1728))
confere("4", (3**6 % 91, pow(3, 90, 91)), (1, 1))
confere("5", (lista(25, 7), passa(25, 7), lista(25, 2), passa(25, 2)), ([18, 24, 1], True, [8, 14, 21], False))
confere("6", (lista(97, 5), passa(97, 5)), ([28, 8, 64, 22, 96], True))
confere("7", [1104 % (p - 1) for p in (5, 13, 17)], [0, 0, 0])
confere("9", all(1 < math.gcd(x - 1, n) < n for n in range(3, 300) for x in range(2, n - 1) if x * x % n == 1))
confere("10", all(passa(n, n - 1) for n in range(3, 2000, 2)))

fig1, ax = plt.subplots(figsize=(10, 4.8))
ax.scatter(list(fracao), list(fracao.values()), s=12, color="tab:blue")
ax.axhline(0.25, color="tab:red", ls="--")
ax.text(700, 0.257, "limite: 1/4", color="tab:red", fontsize=11)
for n, desloca in ((9, (6, -14)), (91, (8, 2)), (703, (8, -4))):
    ax.annotate(str(n), (n, fracao[n]), xytext=desloca, textcoords="offset points", fontsize=11)
ax.set(xlabel="número composto ímpar n", ylabel="fração das bases em que n passa", ylim=(-0.005, 0.28), xlim=(0, 1000))

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
