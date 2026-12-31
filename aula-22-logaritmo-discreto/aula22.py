"""Aula 22 - Logaritmo discreto e troca de chaves: confere os exemplos e as questões e gera as figuras."""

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


def ordem(a, n):
    t, x = 1, a % n
    while x != 1:
        t, x = t + 1, x * a % n
    return t


def phi(n):
    return sum(math.gcd(k, n) == 1 for k in range(1, n + 1))


def primitivas(n):
    return [a for a in range(1, n) if math.gcd(a, n) == 1 and ordem(a, n) == phi(n)]


def shanks(g, b, p):
    """Logaritmo discreto por passos de bebê e de gigante."""
    m = math.isqrt(p - 2) + 1
    bebes = {pow(g, j, p): j for j in range(m)}
    gigante = pow(g, -m, p)
    for i in range(m):
        if b in bebes:
            return i * m + bebes[b]
        b = b * gigante % p


print("--- Teoria e exemplos ---")
confere("ordens módulo 11", (ordem(3, 11), ordem(2, 11), [pow(2, k, 11) for k in range(1, 11)]), (5, 10, [2, 4, 8, 5, 10, 9, 7, 3, 6, 1]))
confere("ordem divide phi", all(phi(n) % ordem(a, n) == 0 for n in range(2, 80) for a in range(1, n) if math.gcd(a, n) == 1))
confere("módulo 8", (primitivas(8), [ordem(a, 8) for a in (3, 5, 7)]), ([], [2, 2, 2]))
eprimo = lambda n: n > 1 and all(n % d for d in range(2, n))
forma = {2, 4} | {c * p**k for p in range(3, 100) if eprimo(p) for k in range(1, 5) for c in (1, 2)}
confere("quem tem raiz primitiva", [n for n in range(2, 100) if primitivas(n)], sorted(n for n in forma if n < 100))
confere("quantidade", all(len(primitivas(p)) == phi(p - 1) for p in range(3, 80) if eprimo(p)))
ind = {pow(2, k, 13): k for k in range(12)}
confere("tabela", [ind[b] for b in range(1, 13)], [0, 1, 4, 2, 9, 5, 11, 3, 8, 10, 7, 6])
confere("Shanks", all(pow(2, shanks(2, b, 101), 101) == b for b in range(1, 101)))
confere("1", ordem(7, 15), 4)
confere("2", (pow(5, 2, 23), pow(5, 11, 23), ordem(5, 23)), (2, 22, 22))
confere("3", [x for x in range(13) if 7 * x % 13 == 5], [10])
confere("4", [x for x in range(13) if x**3 % 13 == 8], [2, 5, 6])
confere("5", (pow(5, 7, 23), pow(5, 13, 23), pow(21, 7, 23), pow(17, 13, 23)), (17, 21, 10, 10))
confere("6", ([pow(2, j, 29) for j in range(6)], pow(2, 6, 29), pow(6, -1, 29), shanks(2, 18, 29)), ([1, 2, 4, 8, 16, 3], 6, 5, 11))
confere("7", (pow(2, 12, 29), pow(2, 5, 29), pow(7, 5, 29), 160 % 29, pow(3, 12, 29), pow(16, -1, 29), 300 % 29), (7, 3, 16, 15, 16, 20, 10))

print("\n--- Questões ---")
confere("1", (ordem(3, 8), ordem(5, 16), ordem(7, 20)), (2, 4, 4))
confere("2", (primitivas(7), primitivas(18)), ([3, 5], [5, 11]))
confere("3", sorted({ordem(a, 23) for a in range(1, 23)}), [1, 2, 11, 22])
confere("4", ([x for x in range(13) if 5 * x % 13 == 11], [x for x in range(13) if x * x % 13 == 10]), ([10], [6, 7]))
confere("5", (pow(2, 5, 29), pow(2, 12, 29), pow(2, 60, 29)), (3, 7, 16))
confere("6", (pow(5, 6, 23), pow(5, 3, 23), 12 * pow(8, 3, 23) % 23, 3 * pow(pow(10, 6, 23), -1, 23) % 23), (8, 10, 3, 12))
confere("7", shanks(5, 20, 23), 5)
confere("8", all(ordem(pow(a, k, 31), 31) == ordem(a, 31) // math.gcd(ordem(a, 31), k) for a in range(1, 31) for k in range(1, 31)))
confere("10", (pow(2, 6, 13), {b for b in ind if ind[b] % 2 == 0} == {x * x % 13 for x in range(1, 13)}), (12, True))

fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
xs = [1 + k / 10 for k in range(1000)]
ax1.plot(xs, [math.log2(x) for x in xs], color="tab:blue", lw=2)
ax1.set(title="log₂ b, nos reais", xlabel="b", ylabel="x")
confere("figura: 2 é raiz primitiva módulo 101", ordem(2, 101), 100)
ax2.scatter(range(1, 101), [shanks(2, b, 101) for b in range(1, 101)], s=16, color="tab:red")
ax2.set(title="ind₂(b) módulo 101", xlabel="b", ylabel="x")
fig1.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
