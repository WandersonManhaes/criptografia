# Aula 5 – Criptografia na Antiguidade: Cítala e César

**Conteúdo:** esteganografia antiga, cítala espartana, cifra de Atbash, cifra de César, representação das letras por números, composição de deslocamentos e força bruta.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- cifrar e decifrar com a cítala e com a cifra de César;
- descrever a cifra de César como uma conta com números de 0 a 25;
- quebrar uma cifra de César por força bruta;
- explicar por que cifrar duas vezes nem sempre aumenta a segurança.

## 1. Os primeiros registros

Há sinais de escrita transformada de propósito no Egito, por volta de 1900 a.C., e em tabletes da Mesopotâmia. Nesses casos, o objetivo nem sempre era o sigilo: podia ser dar solenidade ao texto ou desafiar o leitor.

Escribas hebreus usaram o **Atbash**, que troca a primeira letra do alfabeto pela última, a segunda pela penúltima e assim por diante. No nosso alfabeto, A↔Z, B↔Y, C↔X. Cifrar e decifrar são a mesma operação, e não há chave.

Os gregos deixaram relatos de esteganografia (Aula 1) e, com ela, o primeiro aparelho de cifrar de que se tem notícia.

## 2. Transposição: a cítala

A **cítala** (*skytále*) era um bastão usado pelos espartanos. Enrolava-se nele uma tira de couro e escrevia-se ao longo do bastão. Desenrolada, a tira mostrava as letras embaralhadas. Para ler, era preciso um bastão de mesma espessura. A descrição mais conhecida é de Plutarco, escrita séculos depois, e alguns historiadores discutem se ela era mesmo usada para cifrar.

**Modelo.** Escreva a mensagem em linhas de $`k`$ letras e leia por colunas. O número $`k`$ é a chave.

A mensagem ATACAREMOSAMANHA, com $`k=4`$:

```
A T A C
A R E M
O S A M
A N H A
```

Lendo as colunas: AAOA TRSN AEAH CMMA.

**Força bruta.** Para uma mensagem de $`n`$ letras, só há cerca de $`n`$ valores de $`k`$ a testar.

## 3. Substituição: a cifra de César

Segundo Suetônio, Júlio César (100 a.C. a 44 a.C.) trocava cada letra pela que está **três** posições à frente. Chamamos de cifra de César qualquer deslocamento fixo $`k`$.

Numere as letras de A = 0 a Z = 25. Cifrar é somar $`k`$ e, se passar de 25, subtrair 26. Na linguagem da Aula 14:

```math
E_k(x)=(x+k)\bmod 26,\qquad D_k(y)=(y-k)\bmod 26 .
```

![Discos da cifra de César com chave 3](figura-1.png)

| | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $`x`$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |

| | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $`x`$ | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |

*Convenção deste curso:* alfabeto de 26 letras, sem acentos, espaços nem cedilha. O alfabeto latino da época tinha menos letras.

### Quantas chaves?

Há 26 deslocamentos, mas $`k=0`$ não muda nada. Restam **25 chaves úteis**. Testar todas leva minutos à mão.

A cifra é **simétrica**: quem sabe cifrar sabe decifrar. E é **monoalfabética**: cada letra é sempre trocada pela mesma.

### Cifrar duas vezes

**Proposição.** *Aplicar uma cifra de César de chave $`k_1`$ e depois outra de chave $`k_2`$ é o mesmo que aplicar uma única, de chave $`(k_1+k_2)\bmod26`$.*

**Demonstração.** $`E_{k_2}(E_{k_1}(x))=(x+k_1)+k_2=x+(k_1+k_2)`$, com as contas feitas módulo 26. $`\blacksquare`$

Cifrar duas vezes não ajuda: o atacante continua com 25 chaves a testar. Já combinar **tipos diferentes** de operação, como transposição e substituição, muda o cenário. As cifras modernas exploram essa ideia.

## 4. Exemplos resolvidos

**Exemplo 1 (César).** Cifre CRIPTOGRAFIA com $`k=3`$.

C→F, R→U, I→L, P→S, T→W, O→R, G→J, R→U, A→D, F→I, I→L, A→D. Resultado: FULSWRJUDILD.

**Exemplo 2 (dar a volta).** Cifre a letra Y com $`k=5`$.

$`24+5=29`$ e $`29-26=3`$. É a letra D.

**Exemplo 3 (decifrar).** Decifre DYDQFDU com $`k=3`$.

Volta-se 3 posições: AVANCAR.

**Exemplo 4 (ROT13).** Cifre ESPARTA com $`k=13`$ e cifre o resultado de novo.

ESPARTA → RFCNEGN → ESPARTA. Como $`13+13=26`$, a mesma operação cifra e decifra.

**Exemplo 5 (cítala).** Decifre RCEMEOGAFSANOCMHRHAA, cifrada com $`k=5`$.

São 20 letras e 5 colunas, logo 4 linhas. As colunas são RCEM, EOGA, FSAN, OCMH e RHAA. Lendo por linhas: REFOR COSCH EGAMA MANHA, isto é, REFORÇOS CHEGAM AMANHÃ.

**Exemplo 6 (força bruta).** Decifre UHWLUDU, sabendo que é uma cifra de César.

Testam-se os recuos. Com 1: TGVKTCT. Com 2: SFUJSBS. Com 3: RETIRAR. Só um dos 25 resultados faz sentido.

**Exemplo 7 (Atbash).** Cifre SEGREDO.

S↔H, E↔V, G↔T, R↔I, E↔V, D↔W, O↔L. Resultado: HVTIVWL. Em números, $`x\mapsto25-x`$.

## 5. Erros comuns

- **Esquecer de dar a volta** depois do Z.
- **Somar para decifrar.** Decifrar é subtrair $`k`$ (ou somar $`26-k`$).
- **Contar 26 chaves úteis.** A chave 0 não cifra.
- **Achar que cifrar duas vezes com César dobra a segurança.**
- **Trocar linhas por colunas na cítala** ao decifrar.

## 6. Resumo

- Cítala: transposição, com a largura $`k`$ como chave.
- César: $`x\mapsto(x+k)\bmod26`$, com 25 chaves úteis.
- Composição de Césares é um César.
- As duas caem por força bruta.

## Questões

**Nível 1: conceitos**

1. Cifre ROMA com a cifra original de César.
2. Decifre YVTHCLUJLB, cifrada com $`k=7`$.
3. Classifique em transposição ou substituição: (a) cítala; (b) Atbash; (c) ROT13.

**Nível 2: aplicação**

4. Uma mensagem foi cifrada com $`k=9`$, e o resultado, com $`k=20`$. Que chave única produz o mesmo efeito?
5. Cifre TROPASNONORTE com a cítala de $`k=3`$ e, em seguida, com César de $`k=2`$.
6. Decifre por força bruta: ZLNYLKV.
7. Conhecido o par (texto claro, cifrado) = (P, B), determine a chave de César. Que modelo de ataque é esse?

**Nível 3: raciocínio**

8. Prove que decifrar com chave $`k`$ é o mesmo que cifrar com chave $`26-k`$.
9. Prove que o Atbash, $`x\mapsto25-x`$, é sua própria inversa. Ele é uma cifra de César?
10. Uma mensagem de $`n=pq`$ letras é cifrada com a cítala de largura $`p`$. Mostre que cifrar o resultado com largura $`q`$ recupera a mensagem.

<details>
<summary><b>Gabarito comentado</b></summary>

1. URPD.
2. ROMAVENCEU: "Roma venceu".
3. (a) Transposição. (b) e (c) Substituição.
4. $`9+20=29`$ e $`29-26=3`$.
5. Em linhas de 3: TRO, PAS, NON, ORT, E. Por colunas: TPNOE RAOR OSNT. Com $`k=2`$: VRPQGTCQTQUPV.
6. Com recuo 7, aparece SEGREDO. Os outros recuos não formam palavras.
7. $`1-15=-14`$, e $`-14+26=12`$. A chave é 12. É um ataque de texto claro conhecido: basta **uma** letra.
8. $`y+(26-k)=(y-k)+26`$, e subtrair 26 não muda o resultado módulo 26.
9. $`25-(25-x)=x`$. Não é uma cifra de César: levaria A a Z ($`k=25`$) e B a Y ($`k=23`$), deslocamentos diferentes.
10. Numere as letras de 0 a $`n-1`$. A letra da linha $`i`$ e coluna $`j`$ da primeira grade ($`q`$ linhas, $`p`$ colunas) está na posição $`ip+j`$. Lida por colunas, vai para a posição $`jq+i`$. Na segunda grade, de largura $`q`$, essa posição é a linha $`j`$ e coluna $`i`$. Lida por colunas, vai para $`ip+j`$, a posição original.

</details>

## No computador

[`aula05.py`](aula05.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 4](../aula-04-modelo-seguranca) | [Início](../README.md) | [Aula 6](../aula-06-idade-media)
