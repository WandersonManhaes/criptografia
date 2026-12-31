"""Aula 13 - Crivo de Eratóstenes e distribuição dos primos: confere os exemplos e as questões e gera as figuras."""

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


def crivo(n):
    """Lista dos primos até n."""
    livre = [False, False] + [True] * (n - 1)
    for p in range(2, math.isqrt(n) + 1):
        if livre[p]:
            for m in range(p * p, n + 1, p):
                livre[m] = False
    return [k for k in range(2, n + 1) if livre[k]]


def primo(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


print("--- Teoria e exemplos ---")
P = crivo(10**6)
for x, quantos, aprox, razao in [(10**2, 25, 21.7, 1.151), (10**3, 168, 144.8, 1.161), (10**4, 1229, 1085.7, 1.132),
                                 (10**5, 9592, 8685.9, 1.104), (10**6, 78498, 72382.4, 1.084)]:
    conta = sum(p <= x for p in P)
    confere(f"pi({x})", (conta, round(x / math.log(x), 1), round(conta * math.log(x) / x, 3)), (quantos, aprox, razao))
confere("ln(2^1024)", round(1024 * math.log(2)), 710)
confere("primos de 1024 bits", (1023 * math.log10(2) - math.log10(1024 * math.log(2))) > 305)
confere("1", ([211 % p for p in (2, 3, 5, 7, 11, 13)], primo(211)), ([1, 1, 1, 1, 2, 3], True))
confere("2", 13 * 17, 221)
confere("3", (primo(9973), len(crivo(math.isqrt(9973)))), (True, 25))
confere("4", (round(1e9 / math.log(1e9) / 1e7, 2), round(100 * (1 - 1e9 / math.log(1e9) / 50847534))), (4.83, 5))
confere("5", (round(100 / math.log(1e12), 1), round(250 / math.log(1e12))), (3.6, 9))
confere("6", [n for n in range(114, 127) if primo(n)], [])
confere("7. anos", (round(1e11 / 3.15576e7, -2), round(1e20 / math.log(1e20) / 1e9 / 3.15576e7)), (3200, 69))

print("\n--- Questões ---")
confere("1", [primo(n) for n in (229, 481, 1223)], [True, False, True])
confere("2", [p for p in P if 100 < p < 130], [101, 103, 107, 109, 113, 127])
confere("3", crivo(math.isqrt(1000))[-1], 31)
confere("4", (round(200 / math.log(200), 1), len(crivo(200))), (37.7, 46))
confere("5", (round(2048 * math.log(2), 1), round(1024 * math.log(2))), (1419.6, 710))
confere("6", next(n for n in range(100) if not primo(n * n + n + 41)), 40)
confere("7", [(p, 100 - p) for p in P if p <= 50 and primo(100 - p)], [(3, 97), (11, 89), (17, 83), (29, 71), (41, 59), (47, 53)])

fig1, ax = plt.subplots(figsize=(10, 8))
cores = {2: "#a6cee3", 3: "#b2df8a", 5: "#fdbf6f", 7: "#cab2d6"}
for n in range(1, 121):
    lin, col = divmod(n - 1, 12)
    menor = next((p for p in cores if n % p == 0 and n > p), None)
    ax.add_patch(plt.Rectangle((col, -lin), 1, 1, fc=cores[menor] if menor else "white", ec="gray"))
    ehprimo = n > 1 and menor is None
    ax.text(col + 0.5, -lin + 0.5, str(n), ha="center", va="center", fontsize=13, weight="bold" if ehprimo else "normal",
            color="tab:red" if ehprimo else "black" if n > 1 else "lightgray")
confere("figura: 30 primos até 120", len(crivo(120)), 30)
for i, (p, cor) in enumerate(cores.items()):
    ax.add_patch(plt.Rectangle((0.2 + 3 * i, -10.6), 0.5, 0.5, fc=cor, ec="gray"))
    ax.text(0.85 + 3 * i, -10.35, f"múltiplos de {p}", va="center", fontsize=11)
ax.set(xlim=(-0.1, 12.1), ylim=(-10.8, 1.1))
ax.set_aspect("equal")
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
