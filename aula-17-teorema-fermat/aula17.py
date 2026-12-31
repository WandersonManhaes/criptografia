"""Aula 17 - Teorema de Fermat: confere os exemplos e as questões e gera as figuras."""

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


primo = lambda n: n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))
primos = [p for p in range(2, 200) if primo(p)]

print("--- Teoria e exemplos ---")
confere("tabela módulo 7", [[pow(a, k, 7) for k in range(1, 7)] for a in (2, 3, 4, 5, 6)],
        [[2, 4, 1, 2, 4, 1], [3, 2, 6, 4, 5, 1], [4, 2, 1, 4, 2, 1], [5, 4, 6, 2, 3, 1], [6, 1, 6, 1, 6, 1]])
confere("teorema", all(pow(a, p - 1, p) == 1 for p in primos for a in range(1, p)))
confere("corolário", all(pow(a, p, p) == a % p for p in primos for a in range(300)))
confere("341", (pow(2, 340, 341), 11 * 31), (1, 341))
confere("1", pow(2, 100, 101), 1)
confere("2", pow(3, 1000, 17), 16)
confere("3", pow(100, 50, 13), 3)
confere("4", pow(5, 11, 13), 8)
confere("5", pow(2, 3**100, 7), 1)
soma3 = lambda n: {(x**3 + y**3) % n for x in range(n) for y in range(n)}
confere("6", (soma3(7), 1000004 % 7, soma3(9), 1000004 % 9), ({0, 1, 2, 5, 6}, 5, {0, 1, 2, 7, 8}, 5))
confere("7", [x for x in range(11) if pow(x, 7, 11) == 5], [4])

print("\n--- Questões ---")
confere("1", (pow(5, 12, 13), pow(5, 13, 13), pow(26, 12, 13)), (1, 5, 0))
confere("2", pow(3, 9, 11), 4)
confere("3", pow(2, 14, 15), 4)
confere("4", (pow(7, 222, 11), pow(2, 1000, 13), pow(3, 2026, 23)), (5, 3, 9))
confere("5", sum(k**6 for k in range(1, 7)) % 7, 6)
confere("6", [x for x in range(11) if x**3 % 11 == 2], [7])
confere("7", pow(5, 7**20, 11), 5)
confere("8", {(x * x + y * y) % 8 for x in range(8) for y in range(8)}, {0, 1, 2, 4, 5})
confere("9", all((n**7 - n) % 42 == 0 for n in range(-100, 100)))
confere("10", all((10 ** (p - 1) - 1) % p == 0 for p in primos if p not in (2, 5)))

fig1, ax = plt.subplots(figsize=(9, 4.2))
cores = plt.cm.tab10(range(6))
for k in range(1, 7):
    destino = 3 * k % 7
    ax.annotate("", (destino, 0.22), (k, 0.78), arrowprops={"arrowstyle": "-|>", "color": cores[k - 1], "lw": 2})
    ax.text(k, 0.92, str(k), ha="center", va="center", fontsize=16, color=cores[k - 1], weight="bold")
    ax.text(destino, 0.08, str(destino), ha="center", va="center", fontsize=16, color=cores[k - 1], weight="bold")
ax.text(0.25, 0.92, "k", ha="center", va="center", fontsize=15, style="italic")
ax.text(0.25, 0.08, "3k mod 7", ha="center", va="center", fontsize=13, style="italic")
ax.set(xlim=(-0.3, 6.5), ylim=(0, 1))
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
