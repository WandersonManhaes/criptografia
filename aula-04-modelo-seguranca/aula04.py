"""Aula 4 - Modelo de segurança em rede: confere os exemplos e as questões e gera as figuras."""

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


def chaves(n):
    return math.comb(n, 2)


print("--- Exemplos ---")
confere("1", [chaves(n) for n in (10, 100, 1000)], [45, 4950, 499500])
confere("3", chaves(51) - chaves(50), 50)
confere("5", round(0.05 * 0.10 * 0.02, 10), 0.0001)
confere("6", round(1 - 0.9999**5000, 3), 0.393)
confere("7", (86400 < 2**17, 24 * 3600), (True, 86400))

print("\n--- Questões ---")
confere("4", (chaves(25), 24), (300, 24))
confere("5", next(n for n in range(2, 100) if chaves(n) == 780), 40)
confere("6", round(0.2**4, 10), 0.0016)
confere("7", round(math.log2(10**4), 1), 13.3)
confere("9", next(n for n in range(1, 10000) if 1 - 0.9999**n > 0.5), 6932)

fig1, ax = plt.subplots(figsize=(11.5, 4.6))


def caixa(x, y, nome, cor, larg=1.9, alt=0.8):
    ax.add_patch(plt.Rectangle((x - larg / 2, y - alt / 2), larg, alt, fc=cor, ec="gray", lw=1.3))
    ax.text(x, y, nome, ha="center", va="center", fontsize=10.5)


def seta(a, b, cor="tab:blue", **kw):
    ax.annotate("", b, a, arrowprops={"arrowstyle": "-|>", "lw": 2, "color": cor, **kw})


for x, nome, cor in [(0, "Alice", "#d6e9f8"), (2.8, "cifrar e\nautenticar", "#ffe1c4"), (6, "canal", "#eeeeee"),
                     (9.2, "verificar e\ndecifrar", "#ffe1c4"), (12, "Bob", "#d6f0d6")]:
    caixa(x, 0, nome, cor)
for a, b in [((0.95, 0), (1.85, 0)), ((3.75, 0), (5.05, 0)), ((6.95, 0), (8.25, 0)), ((10.15, 0), (11.05, 0))]:
    seta(a, b)
caixa(6, 2, "terceiro de confiança", "#e6dcf5", larg=3)
caixa(6, -2, "adversário", "#f8d6d6", larg=2.2)
seta((4.5, 2), (2.8, 0.42), "tab:purple", ls="--")
seta((7.5, 2), (9.2, 0.42), "tab:purple", ls="--")
seta((6, -1.6), (6, -0.42), "tab:red")
ax.text(2.6, 1.5, "chave", color="tab:purple", ha="center")
ax.text(9.4, 1.5, "chave", color="tab:purple", ha="center")
ax.set(xlim=(-1.2, 13.2), ylim=(-2.6, 2.6))
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
