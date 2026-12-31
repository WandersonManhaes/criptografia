"""Aula 19 - Teorema de Euler: confere os exemplos e as questões e gera as figuras."""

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


def phi(n):
    """Pela definição."""
    return sum(math.gcd(k, n) == 1 for k in range(1, n + 1))


def phi_fator(n):
    """Pela fatoração."""
    r, p, m = n, 2, n
    while p * p <= m:
        if m % p == 0:
            r -= r // p
            while m % p == 0:
                m //= p
        p += 1
    return r - r // m if m > 1 else r


print("--- Teoria e exemplos ---")
confere("fórmula", all(phi(n) == phi_fator(n) for n in range(1, 600)))
confere("Proposição 2", all(phi(m * n) == phi(m) * phi(n) for m in range(1, 25) for n in range(1, 25) if math.gcd(m, n) == 1))
confere("Teorema 1", all(pow(a, phi(n), n) == 1 for n in range(2, 150) for a in range(1, n) if math.gcd(a, n) == 1))
confere("360", phi(360), 96)
confere("1", (phi(9), [k for k in range(1, 10) if math.gcd(k, 9) == 1]), (6, [1, 2, 4, 5, 7, 8]))
confere("2", (phi(72), phi(100), phi(1001)), (24, 40, 720))
confere("3", pow(3, 1000, 100), 1)
confere("4", (phi(30), pow(7, 83, 30)), (8, 13))
confere("5", (phi(20), pow(7, 7, 20)), (8, 3))
confere("6", (2**4 % 12, 1 in {pow(2, k, 12) for k in range(1, 50)}), (4, False))
confere("7", (43 * 61, phi(2623), 104**2 - 4 * 2623), (2623, 2520, 324))

print("\n--- Questões ---")
confere("1", (phi(90), phi(250), phi(1620)), (24, 100, 432))
confere("2", phi(36), 12)
confere("3", (phi(12), 5**4 % 12), (4, 1))
confere("4", (pow(3, 203, 50), pow(7, 2026, 100)), (27, 49))
confere("5", all(len({k * t % 12 for t in range(12)}) == 12 // math.gcd(k, 12) for k in range(1, 12)))
confere("6", (101 * 113, phi(11413), 214**2 - 4 * 11413), (11413, 11200, 144))
confere("7", [n for n in range(1, 500) if phi(n) == 2], [3, 4, 6])
confere("8", all(phi(n) % 2 == 0 for n in range(3, 400)))
confere("9", all(2 * sum(k for k in range(1, n + 1) if math.gcd(k, n) == 1) == n * phi(n) for n in range(2, 300)))
confere("10", all(sum(phi(d) for d in range(1, n + 1) if n % d == 0) == n for n in range(1, 200)))

fig1, ax = plt.subplots(figsize=(8, 7.5))
conta = 0
for v in range(1, 73):
    lin, col = divmod(v - 1, 8)
    com8, com9 = math.gcd(v, 8) == 1, math.gcd(v, 9) == 1
    conta += com8 and com9
    ax.add_patch(plt.Rectangle((col, -lin), 1, 1, fc="#b2df8a" if com8 and com9 else "#d6e8f7" if com8 else "white", ec="gray"))
    ax.text(col + 0.5, -lin + 0.5, v, ha="center", va="center", fontsize=13, weight="bold" if com8 and com9 else "normal",
            color="black" if com8 else "darkgray")
confere("figura", conta, 4 * 6)
for i, (cor, t) in enumerate((("#b2df8a", "primo com 8 e com 9 (4 × 6)"), ("#d6e8f7", "primo só com 8"))):
    ax.add_patch(plt.Rectangle((0.1 + 4.9 * i, -8.8), 0.4, 0.4, fc=cor, ec="gray"))
    ax.text(0.65 + 4.9 * i, -8.6, t, va="center", fontsize=11)
ax.set(xlim=(-0.1, 8.1), ylim=(-9, 1.1))
ax.set_aspect("equal")
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
