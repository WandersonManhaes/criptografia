"""Aula 6 - Idade Média: cifras monoalfabéticas e análise de frequências: confere os exemplos e as questões e gera as figuras."""

import math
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


def alfabeto_com_chave(palavra):
    return "".join(dict.fromkeys(palavra + ALFABETO))


def substitui(texto, alfabeto):
    return "".join(alfabeto[ALFABETO.index(x)] for x in texto)


def afim(texto, a, b):
    return "".join(ALFABETO[(a * ALFABETO.index(x) + b) % 26] for x in texto)


def padrao(texto):
    vistos = {}
    return [vistos.setdefault(x, len(vistos) + 1) for x in texto]


print("--- Teoria e exemplos ---")
confere("26!", math.factorial(26), 403291461126605635584000000)
validos = [a for a in range(26) if math.gcd(a, 26) == 1]
confere("chaves da afim", len(validos) * 26, 312)
confere("1", substitui("OSOLNASCE", alfabeto_com_chave("MONARQUIA")), "HPHEGMPNR")
confere("2", afim("CIFRA", 5, 8), "SWHPI")
confere("3", ALFABETO[21 * (18 - 8) % 26], "C")
confere("4", afim("AN", 2, 1), "BB")
confere("5", [a for a in range(26) if (4 * a + 8) % 26 == 2], [5, 18])
confere("6", [padrao(t) == padrao("AMANHA") for t in ("XQXRTX", "XQXRTQ", "XQXRXX")], [True, False, False])

print("\n--- Questões ---")
confere("1", alfabeto_com_chave("FRATERNIDADE"), "FRATENIDBCGHJKLMOPQSUVWXYZ")
confere("2", substitui("LIBERDADE", alfabeto_com_chave("FRATERNIDADE")), "HBREPTFTE")
confere("4", afim("LETRA", 7, 3), "CFGSD")
confere("5", (7 * 15 % 26, ALFABETO[15 * (6 - 3) % 26]), (1, "T"))
confere("6", afim("AB", 7, 3), "DK")
confere("7", (padrao("ATACAR"), padrao("BATATA")), ([1, 2, 1, 3, 1, 4], [1, 2, 3, 2, 3, 2]))
confere("10. acaso", round(1 / 26, 3), 0.038)
total = sum(FREQ.values())
confere("10. português", round(sum((v / total) ** 2 for v in FREQ.values()), 3), 0.078)

texto = ("AANALISEDEFREQUENCIASPARTEDEUMAIDEIASIMPLESACIFRATROCAONOMEDECADALETRAMASNAOMUDAONUMERODEVEZESQUEELAAPARECE"
         "EMUMTEXTOLONGOASVOGAISCONTINUAMSENDOASLETRASMAISCOMUNSEALGUMASCONSOANTESCONTINUAMRARASQUEMCONTAOSSIMBOLOS"
         "ECOMPARACOMALINGUADESCOBREPOUCOAPOUCOOSIGNIFICADODECADAUMSEMPRECISARTESTARTODASASCHAVESPOSSIVEIS")
cifrado = substitui(texto, alfabeto_com_chave("MONARQUIA"))
fig1, eixos = plt.subplots(2, 1, figsize=(10, 5.6), sharey=True)
for ax, t, nome, cor in zip(eixos, (texto, cifrado), ("Texto claro", "O mesmo texto cifrado com MONARQUIA: as barras trocam de lugar"),
                            ("tab:blue", "tab:red")):
    c = Counter(t)
    ax.bar(list(ALFABETO), [100 * c[x] / len(t) for x in ALFABETO], color=cor)
    ax.set(ylabel="%", title=nome)
confere("mesmas alturas", sorted(Counter(texto).values()), sorted(Counter(cifrado).values()))
fig1.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
