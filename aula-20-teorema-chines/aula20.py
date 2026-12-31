"""Aula 20 - Teorema chinês dos restos: confere os exemplos e as questões e gera as figuras."""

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


def chines(restos, modulos):
    """Solução única módulo o produto, para módulos primos entre si dois a dois."""
    M = math.prod(modulos)
    return sum(a * (M // m) * pow(M // m, -1, m) for a, m in zip(restos, modulos)) % M, M


def busca(restos, modulos):
    return [x for x in range(math.lcm(*modulos)) if all(x % m == a for a, m in zip(restos, modulos))]


print("--- Teoria e exemplos ---")
confere("Sun Zi", (chines((2, 3, 2), (3, 5, 7)), 2 * 35 * 2 + 3 * 21 + 2 * 15), ((23, 105), 233))
confere("fórmula contra busca", all(busca((a, b, c), (4, 5, 9)) == [chines((a, b, c), (4, 5, 9))[0]]
                                    for a in range(4) for b in range(5) for c in range(9)))
confere("substituição", chines((2, 3), (5, 11)), (47, 55))
confere("2^100 mod 77", (pow(2, 100, 7), pow(2, 100, 11), chines((2, 1), (7, 11))[0], pow(2, 100, 77)), (2, 1, 23, 23))
confere("partes do segredo", [100 % m for m in (11, 13, 17)], [1, 9, 15])
confere("duas partes bastam", [chines(r, m)[0] for r, m in (((1, 9), (11, 13)), ((1, 15), (11, 17)), ((9, 15), (13, 17)))], [100] * 3)
confere("candidatos com uma parte", len([x for x in range(18, 143) if x % 13 == 9]), 10)
confere("1", chines((3, 4), (8, 9)), (67, 72))
confere("2", chines((1, 2, 3), (4, 5, 7)), (17, 140))
confere("3", (6 * 78 + 3 * 66, chines((6, 3), (11, 13))), (666, (94, 143)))
confere("4", busca((1, 2), (4, 6)), [])
confere("5", busca((5, 3), (6, 8)), [11])
confere("6", ([x for x in range(77) if x * x % 77 == 1], math.gcd(33, 77)), ([1, 34, 43, 76], 11))
confere("7", chines((7, 9), (20, 33)), (207, 660))

print("\n--- Questões ---")
confere("1", chines((2, 1), (3, 8)), (17, 24))
confere("2", [math.gcd(*p) == 1 for p in ((9, 14), (12, 15), (16, 81))], [True, False, True])
confere("3", sum(x % 8 == 3 and x % 25 == 7 for x in range(1000)), 5)
confere("4", chines((1, 5, 4), (4, 7, 9)), (229, 252))
confere("5", chines((1, 1, 1, 0), (2, 3, 5, 7))[0], 91)
confere("7", (pow(3, 100, 5), pow(3, 100, 7), pow(3, 100, 35)), (1, 4, 11))
confere("8", all(bool(busca((a, b), (m, n))) == ((a - b) % math.gcd(m, n) == 0)
                 for m in range(2, 11) for n in range(2, 11) for a in range(m) for b in range(n)))
confere("9", all(sum(x * x % (p * q) == 1 for x in range(p * q)) == 4 for p in (3, 5, 7, 11) for q in (13, 17)))

fig1, ax = plt.subplots(figsize=(8.5, 6.2))
casas = {(x % 5, x % 7): x for x in range(35)}
confere("figura: 35 casas diferentes", len(casas), 35)
for (a, b), x in casas.items():
    ax.add_patch(plt.Rectangle((b, -a), 1, 1, fc="#fdbf6f" if x == 23 else plt.cm.Blues(0.05 + 0.5 * x / 35), ec="gray"))
    ax.text(b + 0.5, -a + 0.5, x, ha="center", va="center", fontsize=15, weight="bold" if x == 23 else "normal")
for b in range(7):
    ax.text(b + 0.5, 1.2, b, ha="center", fontsize=12, color="tab:red")
for a in range(5):
    ax.text(-0.25, -a + 0.5, a, va="center", ha="center", fontsize=12, color="tab:red")
ax.text(3.5, 1.55, "resto por 7", ha="center", color="tab:red", fontsize=12)
ax.text(-0.65, -1.5, "resto por 5", va="center", ha="center", rotation=90, color="tab:red", fontsize=12)
ax.text(3.5, -4.45, "23 tem restos 3 (por 5) e 2 (por 7), e nenhum outro tem", ha="center", fontsize=12)
ax.set(xlim=(-0.9, 7.1), ylim=(-4.7, 1.9))
ax.set_aspect("equal")
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
