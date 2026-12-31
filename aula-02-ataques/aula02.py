"""Aula 2 - Ataques a sistemas: confere os exemplos e as questões e gera as figuras."""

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


def entropia(n_simbolos, tamanho):
    return tamanho * math.log2(n_simbolos)


ANO = 365.25 * 86400
print("--- Exemplos ---")
confere("3. possibilidades", 26**8, 208827064576)
confere("3. entropia", round(entropia(26, 8), 1), 37.6)
confere("3. segundos", round(26**8 / 1e10), 21)
confere("4", (round(entropia(94, 8), 1), round(entropia(26, 12), 1)), (52.4, 56.4))
confere("5", round(entropia(7776, 6), 1), 77.5)
confere("7", (80000 / 4, 80000 / 20, 80000 / 4 - 80000 / 20 - 12000), (20000, 4000, 4000))

print("\n--- Questões ---")
confere("4", (10**6, round(entropia(10, 6), 1)), (1000000, 19.9))
confere("5", next(n for n in range(1, 50) if entropia(26, n) > 80), 18)
confere("6. anos", round(94**10 / 1e12 / ANO, 1), 1.7)
confere("7", (2 * 3000, round(0.1 * 2 * 3000), round(0.9 * 2 * 3000) - 5000), (6000, 600, 400))

fig1, eixos = plt.subplots(1, 5, figsize=(14, 2.9))
seta = {"arrowstyle": "-|>", "lw": 2.2, "color": "tab:blue"}
mau = {**seta, "color": "tab:red"}


def caixa(ax, x, y, nome, cor):
    ax.text(x, y, nome, ha="center", va="center", fontsize=10, bbox={"boxstyle": "round,pad=0.4", "fc": cor, "ec": "gray"})


for ax, nome in zip(eixos, ["Fluxo normal", "Interrupção", "Interceptação", "Modificação", "Fabricação"]):
    caixa(ax, 0, 1, "fonte", "#d6e9f8")
    caixa(ax, 4, 1, "destino", "#d6f0d6")
    if nome in ("Fluxo normal", "Interceptação"):
        ax.annotate("", (3.1, 1), (0.8, 1), arrowprops=seta)
    if nome == "Interrupção":
        ax.plot([0.8, 1.9], [1, 1], color="tab:blue", lw=2.2)
        ax.text(2.05, 1, "×", color="tab:red", fontsize=24, ha="center", va="center")
    if nome not in ("Fluxo normal", "Interrupção"):
        caixa(ax, 2, -0.6, "atacante", "#f8d6d6")
    if nome == "Interceptação":
        ax.annotate("", (2, -0.25), (2, 1), arrowprops={**mau, "ls": "--"})
    if nome == "Modificação":
        ax.annotate("", (1.6, -0.25), (0.8, 1), arrowprops=seta)
        ax.annotate("", (3.1, 1), (2.4, -0.25), arrowprops=mau)
    if nome == "Fabricação":
        ax.annotate("", (3.3, 0.7), (2.4, -0.25), arrowprops=mau)
    ax.set(xlim=(-0.9, 4.9), ylim=(-1.1, 1.6), title=nome)
    ax.axis("off")
fig1.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
