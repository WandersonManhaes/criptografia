"""Aula 8 - Século XX: máquinas, sigilo perfeito e cifras de bloco: confere os exemplos e as questões e gera as figuras."""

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


def soma(texto, chave, sentido=1):
    return "".join(ALFABETO[(ALFABETO.index(x) + sentido * ALFABETO.index(k)) % 26] for x, k in zip(texto, chave))


def xor(a, b):
    return "".join("1" if x != y else "0" for x, y in zip(a, b))


print("--- Teoria e exemplos ---")
cabos = math.factorial(26) // (math.factorial(6) * math.factorial(10) * 2**10)
confere("painel da Enigma", cabos, 150738274937250)
total = 60 * 26**3 * cabos
confere("configurações", total, 158962555217826360000)
confere("em bits", round(math.log2(total)), 67)
confere("1", soma("PAZ", "XMC"), "MMB")
confere("2", (soma("MMB", "UEP", -1), soma("MMB", "ZMN", -1)), ("SIM", "NAO"))
confere("3", (xor("1011001", "0110110"), xor("1101111", "0110110")), ("1101111", "1011001"))
cifra, palavra = "XWETTQRAB", "WETTER"
livres = [p + 1 for p in range(len(cifra) - len(palavra) + 1) if all(a != b for a, b in zip(cifra[p:], palavra))]
confere("5. posições possíveis", livres, [4])
confere("6. dias", round(2**56 / 9e10 / 86400, 1), 9.3)
confere("7", f"{2**72:.1e}", "4.7e+21")

print("\n--- Questões ---")
confere("2", xor("110010", "011011"), "101001")
confere("4", xor("100111", "101010"), "001101")
confere("5", soma("FGH", "SOL", -1), "NSW")
confere("6", (8 * 7 * 6, 336 / 60), (336, 5.6))
confere("7", xor("0101", xor("1100", "1010")), "0011")

fig1, ax = plt.subplots(figsize=(9, 3.8))
nomes = ["César", "afim", "Enigma", "DES", "monoalfabética", "AES-128", "AES-256"]
bits = [math.log2(25), math.log2(312), math.log2(total), 56, math.log2(math.factorial(26)), 128, 256]
cores = ["tab:red", "tab:red", "tab:red", "tab:red", "tab:red", "tab:green", "tab:green"]
ax.barh(nomes[::-1], bits[::-1], color=cores[::-1])
for i, b in enumerate(bits[::-1]):
    ax.text(b + 2, i, f"{b:.0f} bits", va="center")
ax.axvline(80, color="gray", ls="--", lw=1.2)
ax.set(xlim=(0, 285), xlabel="tamanho do espaço de chaves (bits)", title="Em vermelho, cifras já quebradas: o tamanho sozinho não decide")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
