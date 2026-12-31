"""Aula 15 - Operações com classes de congruência: confere os exemplos e as questões e gera as figuras."""

from itertools import product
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


def propriedades(R, S):
    return (all((a, a) in R for a in S), all((b, a) in R for a, b in R),
            all((a, d) in R for a, b in R for c, d in R if b == c))


def zeros(n):
    return [a for a in range(1, n) if any(a * b % n == 0 for b in range(1, n))]


print("--- Teoria e exemplos ---")
S = range(1, 13)
confere("tabela: =", propriedades({(a, b) for a in S for b in S if a == b}, S), (True, True, True))
confere("tabela: <=", propriedades({(a, b) for a in S for b in S if a <= b}, S), (True, False, True))
confere("tabela: !=", propriedades({(a, b) for a in S for b in S if a != b}, S), (False, True, False))
confere("tabela: divide", propriedades({(a, b) for a in S for b in S if b % a == 0}, S), (True, False, True))
confere("congruência mod 5", propriedades({(a, b) for a in S for b in S if (a - b) % 5 == 0}, S), (True, True, True))
primos = [n for n in range(2, 60) if all(n % d for d in range(2, n))]
confere("Proposição 3", [n for n in range(2, 60) if not zeros(n)], primos)
confere("1", propriedades({(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)}, [1, 2, 3]), (True, True, True))
confere("2", propriedades({(a, b) for a in S for b in S if abs(a - b) <= 1}, S), (True, True, False))
confere("3", {x % 11 for x in (4, 15, -7)}, {4})
confere("4", [[a * b % 4 for b in (1, 2, 3)] for a in (1, 2, 3)], [[1, 2, 3], [2, 0, 2], [3, 2, 1]])
confere("5", [x for x in range(8) if x * x % 8 == 1], [1, 3, 5, 7])
confere("6", ({(x * x + y * y) % 4 for x in range(4) for y in range(4)}, 1000003 % 4), ({0, 1, 2}, 3))
confere("linhas completas em Z12", [a for a in range(12) if len({a * b % 12 for b in range(12)}) == 12], [1, 5, 7, 11])

print("\n--- Questões ---")
confere("1", propriedades({(1, 2), (1, 3), (2, 2), (2, 3)}, [1, 2, 3, 4]), (False, False, True))
confere("2", (15 % 10, 56 % 10, -3 % 10), (5, 6, 7))
confere("3", zeros(12), [2, 3, 4, 6, 8, 9, 10])
confere("4", ([[(a + b) % 3 for b in range(3)] for a in range(3)], [[a * b % 3 for b in range(3)] for a in range(3)]),
        ([[0, 1, 2], [1, 2, 0], [2, 0, 1]], [[0, 0, 0], [0, 1, 2], [0, 2, 1]]))
confere("5", [x for x in range(15) if x * x % 15 == 4], [2, 7, 8, 13])
confere("6", [x for x in range(6) if (x * x + x) % 6 == 0], [0, 2, 3, 5])
pares = list(product(range(3), repeat=2))
total = sum(all(propriedades({p for p, b in zip(pares, bits) if b}, range(3))) for bits in product((0, 1), repeat=9))
confere("7", total, 5)
confere("8", propriedades({(1, 1)}, [1, 2]), (False, True, True))
confere("9", all([x for x in range(p) if x * x % p == 1] == sorted({1, p - 1}) for p in primos))


def raiz_digital(n):
    while n > 9:
        n = sum(map(int, str(n)))
    return n


confere("10", all(raiz_digital(n) == n % 9 for n in range(1, 5000) if n % 9))

fig1, eixos = plt.subplots(1, 2, figsize=(12, 6))
for ax, n in zip(eixos, (7, 12)):
    tab = [[a * b % n for b in range(n)] for a in range(n)]
    ax.imshow(tab, cmap="Blues", vmin=0, vmax=1.7 * n)
    for a in range(n):
        for b in range(n):
            zero = tab[a][b] == 0
            ax.text(b, a, tab[a][b], ha="center", va="center", fontsize=11, color="tab:red" if zero else "black",
                    weight="bold" if zero else "normal")
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.xaxis.tick_top()
    ax.set_title(f"$\\mathbb{{Z}}_{{{n}}}$ (zeros em vermelho)", pad=12)
fig1.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
