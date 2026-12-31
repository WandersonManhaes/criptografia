"""Aula 9 - Atualidade: chave pública, assinaturas e certificados: confere os exemplos e as questões e gera as figuras."""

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


ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def ascii7(texto):
    return " ".join(f"{ord(x):07b}" for x in texto)


print("--- Teoria e exemplos ---")
confere("PAZ", ascii7("PAZ"), "1010000 1000001 1011010")
confere("1", "".join(chr(int(b, 2)) for b in "1000011 1001000 1000001 1010110 1000101".split()), "CHAVE")
a, b, m = 2, 5, 4
passos = [m + a, m + a + b, m + b]
confere("2", (passos, passos[2] - b), ([6, 11, 9], 4))
confere("3", (passos[1] - passos[0], (passos[0] + passos[2] - passos[1]) % 26), (5, 4))
confere("4", (pow(4, 3, 33), pow(31, 7, 33)), (31, 4))
confere("7", (2**64) ** 2 == 2**128)

print("\n--- Questões ---")
confere("1", ascii7("SOL"), "1010011 1001111 1001100")
confere("4", ALFABETO[(10 + 19 - 3) % 26], "A")
confere("5", (pow(5, 3, 33), pow(26, 7, 33)), (26, 5))
confere("6", (2**7, 2**8), (128, 256))
confere("8", all((m ^ a) ^ (m ^ a ^ b) ^ (m ^ b) == m for m in range(16) for a in range(16) for b in range(16)))

fig1, ax = plt.subplots(figsize=(12, 4.6))


def caixa(x, y, nome, cor, larg=2.1):
    ax.add_patch(plt.Rectangle((x - larg / 2, y - 0.4), larg, 0.8, fc=cor, ec="gray", lw=1.3))
    ax.text(x, y, nome, ha="center", va="center", fontsize=10)


def seta(p, q, cor="tab:blue"):
    ax.annotate("", q, p, arrowprops={"arrowstyle": "-|>", "lw": 2, "color": cor})


caixa(0, 1.2, "mensagem", "#d6e9f8")
caixa(0, -1.2, "chave de sessão k", "#fff2b8")
caixa(3.6, 1.2, "cifrar com k\n(simétrica)", "#ffe1c4")
caixa(3.6, -1.2, "cifrar com a\npública de Bob", "#ffe1c4")
caixa(8.4, 1.2, "decifrar com k", "#ffe1c4")
caixa(8.4, -1.2, "decifrar com a\nprivada de Bob", "#ffe1c4")
caixa(12, 1.2, "mensagem", "#d6f0d6")
seta((1.05, 1.2), (2.55, 1.2))
seta((1.05, -1.2), (2.55, -1.2), "goldenrod")
seta((0.6, -0.8), (3.0, 0.8), "goldenrod")
seta((4.65, 1.2), (7.35, 1.2))
seta((4.65, -1.2), (7.35, -1.2), "goldenrod")
seta((8.4, -0.8), (8.4, 0.8), "goldenrod")
seta((9.45, 1.2), (10.95, 1.2))
for x, nome in [(1.8, "Alice"), (6, "canal aberto"), (10.2, "Bob")]:
    ax.text(x, 2.2, nome, ha="center", fontsize=13, weight="bold")
ax.axvline(5.2, color="lightgray", ls="--")
ax.axvline(6.8, color="lightgray", ls="--")
ax.text(8.6, 0, "k", color="goldenrod", fontsize=13)
ax.set(xlim=(-1.3, 13.3), ylim=(-1.9, 2.6))
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
