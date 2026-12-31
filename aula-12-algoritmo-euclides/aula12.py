"""Aula 12 - Algoritmo de Euclides: confere os exemplos e as questões e gera as figuras."""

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


def euclides(a, b):
    """Devolve o mdc e o número de divisões."""
    passos = 0
    while b:
        a, b, passos = b, a % b, passos + 1
    return a, passos


def estendido(a, b):
    """Devolve d, x, y com a*x + b*y = d = mdc(a, b)."""
    r0, r1, x0, x1, y0, y1 = a, b, 1, 0, 0, 1
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return r0, x0, y0


print("--- Teoria e exemplos ---")
confere("252 e 198", estendido(252, 198), (18, 4, -5))
confere("algoritmo contra a definição", all(euclides(a, b)[0] == max(d for d in range(1, b + 1) if a % d == b % d == 0)
                                            for a in range(1, 60) for b in range(1, 60)))
confere("estendido", all(a * x + b * y == d == math.gcd(a, b) for a in range(1, 80) for b in range(1, 80)
                         for d, x, y in [estendido(a, b)]))
confere("Proposição 1", all(a % b < a / 2 for a in range(1, 200) for b in range(1, a + 1)))
confere("Lamé", all(euclides(a, b)[1] <= 5 * len(str(b)) for b in range(1, 200) for a in range(b, 400)))
confere("1", euclides(1071, 462)[0], 21)
confere("2", 1071 * -3 + 462 * 7, 21)
confere("3", all(math.gcd(5 * n + 3, 3 * n + 2) == 1 for n in range(500)))
confere("4", all(1071 * (-6 + 22 * t) + 462 * (14 - 51 * t) == 42 for t in range(-9, 10)))
confere("5", [(x, y) for x in range(6) for y in range(3) if 20 * x + 50 * y == 100], [(0, 2), (5, 0)])
confere("6", 100 % math.gcd(6, 15), 1)
confere("7", euclides(89, 55), (1, 9))

print("\n--- Questões ---")
confere("1", [euclides(*p)[0] for p in ((143, 77), (1024, 1000), (391, 299))], [11, 8, 23])
confere("2", 143 * 77 // 11, 1001)
confere("4", (35 * 2 + 65 * -1, 15 * -3 + 23 * 2), (5, 1))
confere("5", [(x, y) for x in range(7) for y in range(-20, 20) if 12 * x + 18 * y == 30], [(1, 1), (4, -1)])
confere("6", divmod(1000, 14), (71, 6))
confere("7", 9 * 3 - 13 * 2, 1)

fig1, ax = plt.subplots(figsize=(8, 6.2))
x, y, larg, alt = 0, 0, 252, 198
cores = {198: "#a6cee3", 54: "#b2df8a", 36: "#fdbf6f", 18: "#fb9a99"}
contagem = {}
while larg and alt:
    lado = min(larg, alt)
    ax.add_patch(plt.Rectangle((x, y), lado, lado, fc=cores[lado], ec="black", lw=1.3))
    ax.text(x + lado / 2, y + lado / 2, str(lado), ha="center", va="center", fontsize=max(9, min(22, lado / 5)))
    contagem[lado] = contagem.get(lado, 0) + 1
    if larg >= alt:
        x, larg = x + lado, larg - lado
    else:
        y, alt = y + lado, alt - lado
confere("figura: quadrados de cada lado são os quocientes", contagem, {198: 1, 54: 3, 36: 1, 18: 2})
ax.set(xlim=(-3, 255), ylim=(-3, 201))
ax.set_aspect("equal")
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
