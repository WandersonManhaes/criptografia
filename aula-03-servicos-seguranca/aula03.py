"""Aula 3 - Serviços de segurança: confere os exemplos e as questões e gera as figuras."""

import hashlib
import hmac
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


def digito(doze):
    """Dígito verificador do código de barras de 13 dígitos."""
    soma = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(doze))
    return -soma % 10


def bits_sha256(texto):
    return "".join(f"{b:08b}" for b in hashlib.sha256(texto.encode()).digest())


print("--- Exemplos ---")
confere("2", digito("978030640615"), 7)
x, y = bits_sha256("Pague 100 reais"), bits_sha256("Pague 900 reais")
confere("3. bits diferentes", sum(a != b for a, b in zip(x, y)), 126)
chave, msg = b"chave de teste", b"transferir 100"
selo = hmac.new(chave, msg, "sha256").digest()
confere("MAC aceita a mensagem", hmac.compare_digest(selo, hmac.new(chave, msg, "sha256").digest()))
confere("MAC rejeita a alteração", not hmac.compare_digest(selo, hmac.new(chave, b"transferir 900", "sha256").digest()))
confere("6. horas", 0.001 * 8760, 8.76)
confere("7", (round(0.99 * 0.995, 5), round((1 - 0.01**2) * 0.995, 4)), (0.98505, 0.9949))

print("\n--- Questões ---")
confere("4", digito("789100031550"), 7)
confere("5. minutos", 0.0001 * 8760 * 60, 52.56)
confere("6", 1 - 0.05**3, 0.999875)
base = "978030640615"
erros = [base[:i] + d + base[i + 1:] for i in range(12) for d in "0123456789" if d != base[i]]
confere("8. todo erro simples é detectado", all(digito(e) != digito(base) for e in erros))
passam = {abs(a - b) for a in range(10) for b in range(10) if (2 * (a - b)) % 10 == 0}
confere("9", passam, {0, 5})
confere("10", 2**16 + 1, 65537)

fig1, eixos = plt.subplots(3, 1, figsize=(11, 3.6))
dif = "".join("1" if a != b else "0" for a, b in zip(x, y))
for ax, bits, nome, cor in zip(eixos, (x, y, dif), ("SHA-256 de “Pague 100 reais”", "SHA-256 de “Pague 900 reais”",
                                                 "bits diferentes: 126 de 256"), ("Blues", "Blues", "Reds")):
    ax.imshow([[int(b) for b in bits[i:i + 128]] for i in (0, 128)], cmap=cor, aspect="auto", vmin=0, vmax=1.3)
    ax.set_title(nome, fontsize=11, loc="left")
    ax.set_xticks([])
    ax.set_yticks([])
fig1.tight_layout()

fig1.savefig(Path(__file__).with_name("figura-1.png"), dpi=120, bbox_inches="tight")
plt.show()
