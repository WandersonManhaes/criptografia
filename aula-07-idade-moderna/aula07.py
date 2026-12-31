"""Aula 7 - Idade Moderna: cifras homofônicas e de Vigenère: confere os exemplos e as questões e gera as figuras."""

import math
import random
from collections import Counter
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
FREQ = dict(A=14.63, B=1.04, C=3.88, D=4.99, E=12.57, F=1.02, G=1.30, H=1.28, I=6.18, J=0.40, K=0.02, L=2.78, M=4.74,
            N=5.05, O=10.73, P=2.52, Q=1.20, R=6.53, S=7.81, T=4.34, U=4.63, V=1.67, W=0.01, X=0.21, Y=0.01, Z=0.47)


def vigenere(texto, chave, sentido=1):
    return "".join(ALFABETO[(ALFABETO.index(x) + sentido * ALFABETO.index(chave[i % len(chave)])) % 26]
                   for i, x in enumerate(texto))


def indice(texto):
    n = len(texto)
    return sum(v * (v - 1) for v in Counter(texto).values()) / (n * (n - 1))


print("--- Teoria e exemplos ---")
confere("quadro", vigenere("CIFRADEVIGENERE", "CHAVE"), "EPFMEFLVDKGUEMI")
confere("1", vigenere("ATAQUEAOAMANHECER", "SOL"), "SHLIIPSCLEOYZSNWF")
confere("2", vigenere("EPFMEFLVDKGUEMI", "CHAVE", -1), "CIFRADEVIGENERE")
frase = "ATAQUEAOAMANHECER"
confere("3", [vigenere(frase, "SOL")[i] for i, x in enumerate(frase) if x == "A"], list("SLSLO"))
t = "ASAULASDEMATEMATICAEASAULASDEFISICA"
c = vigenere(t, "SOL")
confere("4", c, "SGLMZLKRPEOEWALLWNSSLKOFDODVSQAGTUO")
confere("4. trechos", (t.find("ASAULASDE", 1), c[:9], c[20:29]), (20, "SGLMZLKRP", "LKOFDODVS"))
confere("5", math.gcd(30, 45, 75, 105), 15)
confere("6", vigenere("EPFME", "CIFRA", -1), "CHAVE")

print("\n--- Questões ---")
confere("3", (26**5, 5 * 26), (11881376, 130))
confere("4", vigenere("ENCONTRODEMADRUGADA", "LUA"), "PHCZHTCIDPGAOLURUDL")
confere("5", math.gcd(24, 36, 60), 12)
confere("6", vigenere("UMNCOT", "SENHOR", -1), "CIAVAC")
confere("7", (300 // 6, 300 // 100), (50, 3))
dupla = vigenere(vigenere("A" * 48, "LUAR"), "BRASIL")
confere("9", dupla[:12] * 4 == dupla and not any(dupla[:p] * (48 // p) == dupla for p in (4, 6)))

random.seed(7)
texto = "".join(random.choices(ALFABETO, [FREQ[x] for x in ALFABETO], k=600))
cifrado = vigenere(texto, "CHAVE")
medias = [sum(indice(cifrado[j::n]) for j in range(n)) / n for n in range(1, 16)]
confere("figura: maiores valores nos múltiplos de 5", {n + 1 for n in sorted(range(15), key=lambda i: -medias[i])[:3]}, {5, 10, 15})
fig1, ax = plt.subplots(figsize=(9, 4))
ax.bar(range(1, 16), medias, color=["tab:red" if n % 5 == 0 else "tab:blue" for n in range(1, 16)])
ax.axhline(0.078, color="gray", ls="--", lw=1.3)
ax.axhline(1 / 26, color="gray", ls=":", lw=1.3)
ax.text(0.3, 0.0795, "português (0,078)", fontsize=10)
ax.text(0.3, 0.0395, "acaso (0,038)", fontsize=10, bbox={"fc": "white", "ec": "none", "alpha": 0.8, "pad": 1})
ax.set(xlabel="tamanho suposto da chave", ylabel="índice de coincidência médio", xticks=range(1, 16), ylim=(0, 0.095))

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
