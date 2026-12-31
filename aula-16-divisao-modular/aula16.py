"""Aula 16 - Divisão modular: confere os exemplos e as questões e gera as figuras."""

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


def inversa(a, n):
    """Inversa de a módulo n pelo algoritmo estendido, ou None."""
    r0, r1, x0, x1 = n, a % n, 0, 1
    while r1:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        x0, x1 = x1, x0 - q * x1
    return x0 % n if r0 == 1 else None


def linear(a, b, n):
    """Todas as soluções de ax = b (mod n)."""
    d = math.gcd(a, n)
    if b % d:
        return []
    m = n // d
    x0 = (b // d) * (inversa(a // d, m) if m > 1 else 0) % m
    return [x0 + m * t for t in range(d)]


num = lambda s: [ord(c) - 65 for c in s]
txt = lambda v: "".join(chr(65 + x) for x in v)
afim = lambda s, a, k: txt([(a * m + k) % 26 for m in num(s)])

print("--- Teoria e exemplos ---")
confere("Teorema 1", all((inversa(a, n) is not None) == (math.gcd(a, n) == 1) for n in range(2, 60) for a in range(1, n)))
confere("inversa", all(a * inversa(a, n) % n == 1 for n in range(2, 60) for a in range(1, n) if math.gcd(a, n) == 1))
confere("Teorema 2", all(linear(a, b, n) == [x for x in range(n) if (a * x - b) % n == 0]
                         for n in range(2, 25) for a in range(1, n) for b in range(n)))
confere("23 mod 41", (inversa(23, 41), 23 * -16 % 41), (25, 1))
confere("valores de a na cifra afim", [a for a in range(26) if math.gcd(a, 26) == 1], [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25])
confere("1", inversa(7, 26), 15)
confere("3", linear(5, 7, 11), [8])
confere("4", linear(6, 15, 21), [6, 13, 20])
confere("5", linear(3, 8, 15), [])
confere("6", (afim("SOL", 7, 3), 15 * (25 - 3) % 26), ("ZXC", 18))
confere("7", [a for a in linear(4, 4, 26)], [1, 14])

print("\n--- Questões ---")
unid = lambda n: [a for a in range(1, n) if math.gcd(a, n) == 1]
confere("1", (unid(9), unid(20)), ([1, 2, 4, 5, 7, 8], [1, 3, 7, 9, 11, 13, 17, 19]))
confere("2", [inversa(a, 7) for a in range(1, 7)], [1, 4, 5, 2, 3, 6])
confere("3", all(((a - b) % 5 == 0) == (6 * (a - b) % 15 == 0) for a in range(15) for b in range(15)))
confere("4", (inversa(45, 91), inversa(17, 60)), (89, 53))
confere("5", (linear(2, 20, 32), linear(9, 12, 33), linear(10, 3, 25)), ([10, 26], [5, 16, 27], []))
confere("6", (afim("PAZ", 5, 8), inversa(5, 26)), ("FID", 21))
confere("7", [(a, k) for a in unid(26) for k in range(26) if afim("DG", a, k) == "CR"], [(5, 13)])
confere("10. Wilson", all((math.factorial(n - 1) % n == n - 1) == all(n % d for d in range(2, n)) for n in range(2, 60)))

fig1, eixos = plt.subplots(1, 2, figsize=(11, 8))
for ax, a in zip(eixos, (5, 4)):
    cor = "tab:blue" if a == 5 else "tab:red"
    usados = {a * m % 26 for m in range(26)}
    for m in range(26):
        ax.plot([0.08, 0.92], [-m, -(a * m % 26)], color=cor, lw=1.1, alpha=0.7)
        ax.text(0, -m, chr(65 + m), ha="center", va="center", fontsize=11)
        ax.text(1, -m, chr(65 + m), ha="center", va="center", fontsize=11, color="black" if m in usados else "lightgray")
    ax.set_title(f"c = {a}m mod 26: {len(usados)} letras atingidas")
    ax.set(xlim=(-0.1, 1.1), ylim=(-26, 1))
    ax.axis("off")
fig1.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
