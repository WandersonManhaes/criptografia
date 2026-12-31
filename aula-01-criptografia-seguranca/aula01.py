"""Aula 1 - Criptografia e segurança da informação: confere os exemplos e as questões e gera as figuras."""

import base64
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


ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def desloca(texto, k):
    return "".join(ALFABETO[(ALFABETO.index(x) + k) % 26] for x in texto)


def duas_linhas(texto):
    return texto[::2] + texto[1::2]


def esconde(bits, numeros):
    """Guarda cada bit no último bit do número correspondente."""
    return [n - n % 2 + b for b, n in zip(bits, numeros)]


print("--- Exemplos ---")
confere("1", desloca("ZEBRA", 1), "AFCSB")
confere("2", duas_linhas("CRIPTOGRAFIA"), "CITGAIRPORFA")
confere("3(c). Base64 se desfaz sem chave", base64.b64decode(base64.b64encode(b"segredo")), b"segredo")
confere("4", esconde([1, 0, 1], [200, 201, 150]), [201, 200, 151])
confere("5. dias", round(2**56 / 1e9 / 86400), 834)
confere("6. anos > 10^19", 2**128 / 1e12 / (365.25 * 86400) > 1e19)
confere("7", 2**64 // 2**56, 256)

print("\n--- Questões ---")
confere("2", desloca("FTDPMB", -1), "ESCOLA")
confere("4", duas_linhas("SEGURANCA"), "SGRNAEUAC")
confere("5. chaves", 2**40, 1099511627776)
confere("5. dias", round(2**40 / 1e6 / 86400, 1), 12.7)
confere("6", math.ceil(math.log2(100 * 8766)), 20)
confere("8", (math.factorial(10), math.ceil(math.log2(math.factorial(10)))), (3628800, 22))

fig1, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))
palavra = "SEGREDO"
for linha, (nome, texto) in enumerate([("texto claro", palavra), ("substituição (+1)", desloca(palavra, 1)),
                                       ("transposição", duas_linhas(palavra))]):
    ax1.text(-0.8, -linha, nome, ha="right", va="center", fontsize=11)
    for i, letra in enumerate(texto):
        cor = "white" if linha == 0 else "#ffe1c4" if linha == 1 else "#d6e9f8"
        ax1.text(i, -linha, letra, ha="center", va="center", fontsize=15, family="monospace",
                 bbox={"boxstyle": "square,pad=0.45", "fc": cor, "ec": "gray"})
ax1.set(xlim=(-5, 7), ylim=(-2.7, 0.7), title="As duas operações básicas")
ax1.axis("off")
bits = list(range(20, 161, 4))
ax2.semilogy(bits, [2**b / 1e12 / (365.25 * 86400) for b in bits], color="tab:blue", lw=2)
ax2.axhline(1.4e10, color="tab:red", ls="--")
ax2.text(22, 5e10, "idade do universo", color="tab:red")
for b in (56, 128):
    ax2.axvline(b, color="gray", ls=":", lw=1)
ax2.set(xlabel="bits da chave", ylabel="anos", title="Força bruta com $10^{12}$ chaves por segundo", xticks=[20, 56, 80, 128, 160])
ax2.grid(alpha=0.3)
fig1.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
