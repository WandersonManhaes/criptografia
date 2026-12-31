"""Aula 21 - RSA: confere os exemplos e as questões e gera as figuras."""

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


def chaves(p, q, e):
    n, f = p * q, (p - 1) * (q - 1)
    assert math.gcd(e, f) == 1
    return n, e, pow(e, -1, f)


def fermat(n):
    """Fatora n = p q com p e q próximos."""
    x = math.isqrt(n)
    x += x * x < n
    while math.isqrt(x * x - n) ** 2 != x * x - n:
        x += 1
    y = math.isqrt(x * x - n)
    return x - y, x + y


print("--- Teoria e exemplos ---")
confere("Teorema 1, para todo m", all(pow(m, e * d, n) == m for p, q, e0 in ((3, 11, 3), (5, 17, 3), (7, 13, 5), (43, 61, 11))
                                       for n, e, d in [chaves(p, q, e0)] for m in range(n)))
confere("par da Aula 9", chaves(3, 11, 3), (33, 3, 7))
n, e, d = chaves(43, 61, 11)
confere("chaves", (n, d, 11 * 229 + 1), (2623, 2291, 2520))
confere("quadrados", [pow(1408, k, n) for k in (2, 4, 8)], [2099, 1784, 957])
confere("cifrar", pow(1408, e, n), 65)
confere("decifrar em partes", (65 % 43, 65 % 61, d % 42, d % 60, pow(22, 23, 43), pow(4, 11, 61)), (22, 4, 23, 11, 32, 5))
confere("decifrar", pow(65, d, n), 1408)
confere("algarismos de 2048 bits", len(str(2**2048 - 1)), 617)
confere("1", chaves(5, 17, 3), (85, 3, 43))
confere("2", pow(9, 3, 85), 49)
confere("3", (pow(4, 3, 5), pow(15, 11, 17), pow(49, 43, 85)), (4, 9, 9))
confere("4", (math.gcd(6, 64), pow(2, 6, 85), pow(83, 6, 85)), (2, 64, 64))
confere("5", (47 * 59, math.gcd(3, 46 * 58), 12**3), (2773, 1, 1728))
confere("6", fermat(8051), (83, 97))
confere("7", (pow(100, d, n), pow(1056, e, n)), (1056, 100))

print("\n--- Questões ---")
confere("1", (chaves(5, 11, 3), pow(8, 3, 55)), ((55, 3, 27), 17))
confere("4", (chaves(11, 17, 7), pow(4, 1, 11), pow(8, 7, 17), pow(93, 23, 187)), ((187, 7, 23), 4, 15, 15))
confere("5", (pow(2, 27, 55), pow(18, 3, 55)), (18, 2))
confere("6", (math.gcd(2623, 3053), 43 * 61, 43 * 71), (43, 2623, 3053))
r = 5
confere("8", pow(65 * pow(r, e, n), d, n) * pow(r, -1, n) % n, 1408)
c1, c2 = pow(1408, 11, n), pow(1408, 13, n)
confere("9", 11 * 6 + 13 * -5, 1)
confere("9, valor", pow(c1, 6, n) * pow(c2, -5, n) % n, 1408)
confere("10", all(sum(pow(m, k, 85) == m for m in range(85)) >= 9 for k in (3, 5, 7, 11)))

fig1, ax = plt.subplots(figsize=(11, 5))
caixas = {"Bob": (0.02, "#d5f0d5", "Bob (dono das chaves)", ["p = 43, q = 61", "φ(n) = 2520", "d = 2291", "65^2291 mod 2623 = 1408"]),
          "canal": (0.36, "#fde0c5", "Canal aberto (todos veem)", ["n = 2623", "e = 11", "c = 65"]),
          "Alice": (0.70, "#d6e8f7", "Alice", ["m = 1408 (OI)", "1408^11 mod 2623 = 65"])}
for x, cor, titulo, linhas in caixas.values():
    ax.add_patch(plt.Rectangle((x, 0.18), 0.28, 0.68, fc=cor, ec="gray"))
    ax.text(x + 0.14, 0.92, titulo, ha="center", fontsize=12, weight="bold")
    for i, t in enumerate(linhas):
        ax.text(x + 0.14, 0.76 - 0.15 * i, t, ha="center", fontsize=11.5)
seta = {"arrowstyle": "-|>", "lw": 2, "color": "tab:blue"}
ax.annotate("", (0.36, 0.7), (0.30, 0.7), arrowprops=seta)
ax.annotate("", (0.70, 0.7), (0.64, 0.7), arrowprops=seta)
ax.annotate("", (0.64, 0.4), (0.70, 0.4), arrowprops={**seta, "color": "tab:red"})
ax.annotate("", (0.30, 0.4), (0.36, 0.4), arrowprops={**seta, "color": "tab:red"})
ax.text(0.5, 0.06, "azul: chave pública       vermelho: mensagem cifrada", ha="center", fontsize=12)
ax.set(xlim=(0, 1), ylim=(0, 1))
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
