"""Aula 14 - Aritmética modular: congruências: confere os exemplos e as questões e gera as figuras."""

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


def potencia(a, k, n):
    """a^k mod n por quadrados sucessivos. Devolve também o número de multiplicações."""
    r, contas = 1, 0
    while k:
        if k & 1:
            r, contas = r * a % n, contas + 1
        a, k, contas = a * a % n, k >> 1, contas + 1
    return r, contas


print("--- Teoria e exemplos ---")
confere("potência rápida contra pow", all(potencia(a, k, n)[0] == pow(a, k, n) for a in range(12) for k in range(1, 40) for n in range(2, 30)))
confere("3^45 mod 100", ([pow(3, 2**i, 100) for i in range(1, 6)], potencia(3, 45, 100)[0]), ([9, 81, 61, 21, 41], 43))
confere("custo com 2048 bits", potencia(3, 2**2048 - 1, 1001)[1], 4096)
confere("9 e 11", all(N % 9 == sum(map(int, str(N))) % 9 and N % 11 == sum((-1) ** i * int(c) for i, c in enumerate(str(N)[::-1])) % 11
                      for N in range(1, 5000)))
confere("2", 100 % 7, 2)
confere("3", chr(65 + (1 - 5) % 26), "W")
confere("4", (987654321 % 9, 987654321 % 11), (0, 5))
confere("5", pow(2, 303, 15), 8)
ean = "789012345678"
soma = sum(int(c) * (3 if i % 2 else 1) for i, c in enumerate(ean))
confere("6", (soma, -soma % 10), (116, 4))
confere("7", all(e % 10 and 3 * e % 10 for e in range(-9, 10) if e))

print("\n--- Questões ---")
confere("1", [(a - b) % n == 0 for a, b, n in ((25, 1, 12), (-5, 14, 3), (12, 2, 3), (-7, 3, 10))], [True, False, False, True])
confere("2", ((47 + 38) % 10, 47 * 38 % 10, -31 % 26), (5, 6, 21))
confere("3", (22 + 1000) % 24, 14)
confere("4", pow(7, 250, 48), 1)
confere("5", ([pow(5, 2**i, 23) for i in range(1, 6)], pow(5, 37, 23)), ([2, 4, 16, 3, 9], 19))
confere("6", pow(7, 2026, 10), 9)
confere("7", [x for x in range(10) if (7304 + 10 * x) % 11 == 0], [0])
confere("8", {n * n % 10 for n in range(10)}, {0, 1, 4, 5, 6, 9})
confere("10", all((3 ** (2 * n + 1) + 2 ** (n + 2)) % 7 == 0 for n in range(60)))

fig1, ax = plt.subplots(figsize=(7, 7))
pos = lambda k, r=1.0: (r * math.sin(2 * math.pi * k / 26), r * math.cos(2 * math.pi * k / 26))
ax.add_patch(plt.Circle((0, 0), 1, fill=False, color="gray"))
for k in range(26):
    ax.plot(*pos(k), "o", color="black", ms=4)
    ax.text(*pos(k, 1.13), f"{chr(65 + k)}\n{k}", ha="center", va="center", fontsize=10)
for ini, cor in ((3, "tab:blue"), (23, "tab:red")):
    fim = (ini + 5) % 26
    ax.annotate("", pos(fim, 0.95), pos(ini, 0.95), arrowprops={"arrowstyle": "-|>", "color": cor, "lw": 2, "connectionstyle": "arc3,rad=0.25"})
    ax.plot(*pos(ini), "o", color=cor, ms=8)
    ax.plot(*pos(fim), "o", color=cor, ms=8)
ax.text(0, 0.12, "D + 5:  3 + 5 = 8 → I", color="tab:blue", ha="center", fontsize=13)
ax.text(0, -0.12, "X + 5:  23 + 5 = 28 ≡ 2 → C", color="tab:red", ha="center", fontsize=13)
confere("figura", ((3 + 5) % 26, (23 + 5) % 26), (8, 2))
ax.set(xlim=(-1.25, 1.25), ylim=(-1.25, 1.25))
ax.set_aspect("equal")
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
