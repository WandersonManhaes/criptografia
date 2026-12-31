"""Aula 5 - Criptografia na Antiguidade: Cítala e César: confere os exemplos e as questões e gera as figuras."""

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


def cesar(texto, k):
    return "".join(ALFABETO[(ALFABETO.index(x) + k) % 26] for x in texto)


def citala(texto, k):
    """Escreve em linhas de k letras e lê por colunas."""
    return "".join(texto[j::k] for j in range(k))


def le_citala(cifrado, k):
    """Desfaz a cítala, mesmo com a última linha incompleta."""
    ordem = [i for j in range(k) for i in range(j, len(cifrado), k)]
    texto = [""] * len(cifrado)
    for letra, i in zip(cifrado, ordem):
        texto[i] = letra
    return "".join(texto)


def atbash(texto):
    return "".join(ALFABETO[25 - ALFABETO.index(x)] for x in texto)


print("--- Teoria e exemplos ---")
confere("cítala", citala("ATACAREMOSAMANHA", 4), "AAOATRSNAEAHCMMA")
confere("1", cesar("CRIPTOGRAFIA", 3), "FULSWRJUDILD")
confere("2", cesar("Y", 5), "D")
confere("3", cesar("DYDQFDU", -3), "AVANCAR")
confere("4", (cesar("ESPARTA", 13), cesar("RFCNEGN", 13)), ("RFCNEGN", "ESPARTA"))
confere("5", le_citala("RCEMEOGAFSANOCMHRHAA", 5), "REFORCOSCHEGAMAMANHA")
confere("6", [cesar("UHWLUDU", -k) for k in (1, 2, 3)], ["TGVKTCT", "SFUJSBS", "RETIRAR"])
confere("7", atbash("SEGREDO"), "HVTIVWL")

print("\n--- Questões ---")
confere("1", cesar("ROMA", 3), "URPD")
confere("2", cesar("YVTHCLUJLB", -7), "ROMAVENCEU")
confere("4", cesar(cesar(ALFABETO, 9), 20) == cesar(ALFABETO, 3))
confere("5", (citala("TROPASNONORTE", 3), cesar(citala("TROPASNONORTE", 3), 2)), ("TPNOERAOROSNT", "VRPQGTCQTQUPV"))
confere("6", cesar("ZLNYLKV", -7), "SEGREDO")
confere("7", (ALFABETO.index("B") - ALFABETO.index("P")) % 26, 12)
confere("8", all(cesar(ALFABETO, -k) == cesar(ALFABETO, 26 - k) for k in range(26)))
confere("9", atbash(atbash(ALFABETO)), ALFABETO)
confere("10", all(citala(citala("ABCDEFGHIJKLMNOPQRSTUVWX"[:p * q], p), q) == "ABCDEFGHIJKLMNOPQRSTUVWX"[:p * q]
                  for p in range(2, 7) for q in range(2, 5)))

fig1, ax = plt.subplots(figsize=(6.4, 6.4))
for raio, k, cor in [(1.0, 0, "tab:blue"), (0.78, 3, "tab:red")]:
    ax.add_patch(plt.Circle((0, 0), raio + 0.1, fc="#d6e9f8" if k == 0 else "#fbe3d6", ec="gray"))
    for i in range(26):
        t = math.pi / 2 - 2 * math.pi * i / 26
        ax.text(raio * math.cos(t), raio * math.sin(t), ALFABETO[(i + k) % 26], ha="center", va="center", color=cor, fontsize=13)
ax.add_patch(plt.Circle((0, 0), 0.66, fc="white", ec="gray"))
ax.text(0, 0, "fora: texto claro\ndentro: texto cifrado\n(k = 3)", ha="center", va="center", fontsize=12)
ax.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15))
ax.set_aspect("equal")
ax.axis("off")

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
