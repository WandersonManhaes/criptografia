"""Aula 11 - Algoritmo da divisão, mdc e mmc: confere os exemplos e as questões e gera as figuras."""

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


print("--- Teoria e exemplos ---")
confere("-17 por 5", divmod(-17, 5), (-4, 3))
confere("divisores comuns", [d for d in range(1, 31) if 30 % d == 0 and 24 % d == 0], [1, 2, 3, 6])
confere("360 e 84", (math.gcd(360, 84), math.lcm(360, 84)), (12, 2520))
menor = min(v for x in range(-60, 61) for y in range(-60, 61) if (v := 30 * x + 24 * y) > 0)
confere("Teorema 2, em um caso", menor, math.gcd(30, 24))
confere("Proposição 2", all(math.gcd(a, b) * math.lcm(a, b) == a * b for a in range(1, 80) for b in range(1, 80)))
confere("1", divmod(1234, 37), (33, 13))
confere("2", divmod(-100, 7), (-15, 5))
confere("3", {n * n % 4 for n in range(100)}, {0, 1})
confere("4", 50 * -1 + 30 * 2, math.gcd(50, 30))
confere("5", (20 % math.gcd(6, 15), 6 * 1 + 15 * 1), (2, 21))
confere("6", math.lcm(12, 18), 36)

print("\n--- Questões ---")
confere("1", [divmod(47, 18), divmod(-1, 9), divmod(5, 12)], [(2, 11), (-1, 8), (0, 5)])
confere("2", (math.gcd(315, 250), math.lcm(315, 250)), (5, 15750))
confere("4", ({5 * n % 12 for n in range(7, 200, 12)}, {n % 4 for n in range(7, 200, 12)}), ({11}, {3}))
confere("5", (6 * 180 // 36, math.gcd(36, 30), math.lcm(36, 30)), (30, 6, 180))
confere("6", math.lcm(4, 6, 10), 60)
confere("7", sorted({v for x in range(-30, 31) for y in range(-30, 31) if 0 < (v := 14 * x + 21 * y) < 30}), [7, 14, 21, 28])
confere("8", {n * n % 8 for n in range(1, 200, 2)}, {1})
confere("9", all(math.gcd(a, b * c) == 1 for a in range(1, 25) for b in range(1, 25) for c in range(1, 25)
                 if math.gcd(a, b) == math.gcd(a, c) == 1))

fig1, eixos = plt.subplots(2, 1, figsize=(11, 3.6))
for ax, a, q in zip(eixos, (17, -17), (3, -4)):
    ini = 5 * q
    ax.axhline(0, color="black", lw=1.2)
    for m in range(ini - 5, ini + 11, 5):
        ax.plot([m, m], [-0.12, 0.12], color="tab:blue", lw=2)
        ax.text(m, -0.42, str(m).replace("-", "−"), ha="center", color="tab:blue", fontsize=12)
    ax.annotate("", (a, 0.28), (ini, 0.28), arrowprops={"arrowstyle": "-|>", "color": "tab:red", "lw": 2})
    ax.text((a + ini) / 2, 0.42, f"r = {a - ini}", ha="center", color="tab:red", fontsize=12)
    ax.plot(a, 0, "o", color="tab:red", ms=8)
    sinal = str(a).replace("-", "−")
    ax.text(a + 0.1, -0.42, sinal, ha="center", color="tab:red", fontsize=12)
    ax.set_title(f"{sinal} = 5·({str(q).replace('-', '−')}) + {a - ini}", fontsize=12)
    ax.set(xlim=(ini - 6, ini + 11), ylim=(-0.6, 0.7))
    ax.axis("off")
fig1.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
