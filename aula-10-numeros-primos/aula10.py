"""Aula 10 - Divisibilidade e números primos: confere os exemplos e as questões e gera as figuras."""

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


def primo(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def fatora(n):
    """Fatoração como dicionário {primo: expoente}."""
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisores(n):
    return [d for d in range(1, n + 1) if n % d == 0]


print("--- Teoria e exemplos ---")
confere("30031", (2 * 3 * 5 * 7 * 11 * 13 + 1, fatora(30031)), (30031, {59: 1, 509: 1}))
confere("2^11 - 1", fatora(2**11 - 1), {23: 1, 89: 1})
confere("algarismos do recorde (milhões)", int(136279841 * math.log10(2) / 1e6), 41)
confere("d(n) pela fórmula", all(len(divisores(n)) == math.prod(e + 1 for e in fatora(n).values()) for n in range(2, 1000)))
confere("2", fatora(2520), {2: 3, 3: 2, 5: 1, 7: 1})
confere("3", len(divisores(2520)), 48)
confere("4", (primo(31), sum(divisores(496)) - 496), (True, 496))
confere("5", (2 * 3 * 7 + 1, primo(43)), (43, True))
confere("6", all((len(divisores(n)) % 2 == 1) == (math.isqrt(n) ** 2 == n) for n in range(1, 500)))
confere("7", (primo(7919), primo(7907), 7919 * 7907, sum(map(primo, range(7908)))), (True, True, 62615533, 999))

print("\n--- Questões ---")
confere("2", (fatora(360), fatora(1001)), ({2: 3, 3: 2, 5: 1}, {7: 1, 11: 1, 13: 1}))
confere("3", (len(divisores(360)), len(divisores(1001))), (24, 8))
confere("4", (primo(127), sum(divisores(8128)) - 8128), (True, 8128))
confere("5", next(n for n in range(1, 1000) if len(divisores(n)) == 10), 48)
confere("6", [(p, p + 2) for p in range(2, 40) if primo(p) and primo(p + 2)][:5], [(3, 5), (5, 7), (11, 13), (17, 19), (29, 31)])
confere("7", [n for n in range(1, 100) if (5 * n + 12) % n == 0], [1, 2, 3, 4, 6, 12])
confere("8", [p for p in range(2, 5000) if primo(p) and primo(p + 2) and primo(p + 4)], [3])
confere("9", all(primo(n) for n in range(2, 32) if primo(2**n - 1)))
confere("10", all((math.factorial(101) + k) % k == 0 for k in range(2, 102)))

lado = 101
x, y, dx, dy = 0, 0, 1, 0
px, py = [], []
passo, conta, voltas = 1, 0, 0
for n in range(1, lado * lado + 1):
    if primo(n):
        px.append(x)
        py.append(y)
    x, y, conta = x + dx, y + dy, conta + 1
    if conta == passo:
        conta, voltas, dx, dy = 0, voltas + 1, -dy, dx
        passo += voltas % 2 == 0
fig1, ax = plt.subplots(figsize=(6.5, 6.5))
ax.scatter(px, py, s=9, marker="s", color="tab:blue", linewidths=0)
ax.plot(0, 0, "o", color="tab:red", ms=5)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title(f"Primos até {lado * lado}")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
