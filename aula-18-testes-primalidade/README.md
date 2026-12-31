# Aula 18 – Testes de primalidade de Fermat e de Miller-Rabin

**Conteúdo:** teste de Fermat, pseudoprimos, números de Carmichael, teste de Miller-Rabin e geração de primos grandes.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- usar o teste de Fermat e interpretar os dois resultados possíveis;
- explicar o que são pseudoprimos e números de Carmichael;
- aplicar o teste de Miller-Rabin;
- descrever como se geram primos com centenas de algarismos.

## 1. O problema

A divisão sucessiva (Aula 13) serve para números pequenos. Para um número de 300 algarismos, precisamos de um teste que **não procure fatores**. O pequeno teorema de Fermat dá a ideia.

## 2. O teste de Fermat

> Dado $`n`$ ímpar, escolha $`b`$ com $`1<b<n`$ e calcule $`b^{n-1}\bmod n`$.
>
> - Se o resultado **não é 1**, $`n`$ é **composto**, com certeza.
> - Se é 1, $`n`$ é **provavelmente** primo.

Com quadrados sucessivos, a conta é rápida.

### Definição (pseudoprimo)

Um número **composto** $`n`$ com $`b^{n-1}\equiv1\pmod n`$ é um **pseudoprimo para a base** $`b`$.

Os primeiros para a base 2 são 341, 561, 645, 1105, 1387, 1729, 1905 e 2047. São raros: até 1000, só três, contra 168 primos. E trocar a base costuma desmascará-los: $`3^{340}\equiv56\pmod{341}`$.

### Números de Carmichael

Há compostos que enganam o teste em **todas** as bases primas com $`n`$. São os **números de Carmichael**: 561, 1105, 1729, 2465, 2821, 6601, 8911, ...

**Por que 561 engana.** $`561=3\cdot11\cdot17`$, e 560 é múltiplo de 2, de 10 e de 16. Se $`\text{mdc}(b,561)=1`$, o teorema de Fermat dá $`b^{560}\equiv1`$ módulo 3, módulo 11 e módulo 17. Logo 561 divide $`b^{560}-1`$.

Alford, Granville e Pomerance provaram, em 1994, que há infinitos. O teste precisa ser reforçado.

## 3. O teste de Miller-Rabin

A ideia é usar outro fato: módulo um primo, **1 só tem as raízes quadradas 1 e −1** (Aula 15, Questão 9).

### Teorema 1

*Seja $`p`$ um primo ímpar e escreva $`p-1=2^s d`$, com $`d`$ ímpar. Se $`p\nmid b`$, então ou $`b^d\equiv1\pmod p`$, ou algum termo da lista*

```math
b^d,\ b^{2d},\ b^{4d},\dots,\ b^{2^{s-1}d}
```

*é congruente a $`-1`$.*

**Demonstração.** Cada termo é o quadrado do anterior, e o quadrado do último é $`b^{p-1}\equiv1`$. Se todos os termos são 1, então $`b^d\equiv1`$. Senão, tome o último diferente de 1. O quadrado dele é 1. Como $`p`$ é primo, ele é $`-1`$. $`\blacksquare`$

> **Teste.** Escreva $`n-1=2^sd`$. Se nenhuma das duas condições ocorre, $`n`$ é **composto**, e $`b`$ é uma **testemunha**. Se uma ocorre, $`n`$ **passa** na base $`b`$.

**561 é pego.** $`560=2^4\cdot35`$. Com $`b=2`$: $`2^{35}\equiv263`$, $`2^{70}\equiv166`$, $`2^{140}\equiv67`$, $`2^{280}\equiv1`$. O primeiro não é 1, e o $`-1`$ (560) não aparece. Composto. Repare no 67: seu quadrado é 1, sem que ele seja 1 ou $`-1`$.

### A probabilidade de erro

Um composto que passa em uma base é **pseudoprimo forte** para ela. O menor para a base 2 é 2047. Mas aqui não existe o análogo dos números de Carmichael:

*Se $`n`$ é ímpar e composto, ele passa em no máximo $`\frac14`$ das bases entre 1 e $`n-1`$.* (Monier e Rabin; sem demonstração.)

Com $`k`$ bases sorteadas ao acaso, um composto passa em todas com probabilidade de no máximo $`4^{-k}`$. Com 40 bases, é menos de $`10^{-24}`$.

![Fração de bases em que cada composto ímpar passa](figura-1.png)

**Prova ou teste?** O AKS (Agrawal, Kayal e Saxena, 2002) decide **com certeza** em tempo polinomial. Na prática, usam-se os testes probabilísticos, bem mais rápidos.

## 4. Como gerar um primo grande

1. Sorteie um ímpar do tamanho desejado, com um gerador próprio para criptografia.
2. Divida por primos pequenos. A maioria dos compostos cai aqui.
3. Aplique Miller-Rabin com várias bases.
4. Se falhar, sorteie outro.

Pela Aula 13, um ímpar de 1024 bits é primo em cerca de 1 a cada 355 casos.

**A qualidade do sorteio importa.** Em 2012, dois grupos de pesquisa recolheram milhões de chaves públicas na internet e acharam pares com um primo em comum, por causa de geradores ruins. Nesses casos, o mdc dos módulos entrega os dois fatores, sem fatoração.

## 5. Exemplos resolvidos

**Exemplo 1 (composto).** Use o teste de Fermat, com base 2, para $`n=15`$.

$`2^{14}=(2^4)^3\cdot2^2\equiv4\ne1`$. Composto.

**Exemplo 2 (pseudoprimo).** Mostre que 15 é pseudoprimo para a base 4.

$`4^{14}=(4^2)^7\equiv1^7=1\pmod{15}`$, e 15 é composto.

**Exemplo 3 (341).** Mostre que $`2^{340}\equiv1\pmod{341}`$.

$`2^{10}=1024=3\cdot341+1\equiv1`$. Então $`2^{340}=(2^{10})^{34}\equiv1`$. E $`341=11\cdot31`$.

**Exemplo 4 (Miller-Rabin em um primo).** Teste 41 com base 3.

$`40=2^3\cdot5`$. $`3^5=243\equiv38`$; $`38^2\equiv9`$; $`9^2=81\equiv40\equiv-1`$. Passa.

**Exemplo 5 (341 no teste forte).** Teste 341 com base 2.

$`340=2^2\cdot85`$. $`2^{85}=(2^{10})^8\cdot2^5\equiv32`$. $`32^2=1024\equiv1`$. Nem 1 no início, nem $`-1`$. Composto. Passava em Fermat e é pego aqui.

**Exemplo 6 (fator de brinde).** Use o Exemplo 5 para fatorar 341.

$`32^2\equiv1`$, logo $`341\mid31\cdot33`$. $`\text{mdc}(31,341)=31`$ e $`\text{mdc}(33,341)=11`$.

**Exemplo 7 (quantas bases).** Quantas bases ao acaso garantem erro menor que $`10^{-9}`$?

$`4^{-k}<10^{-9}`$ dá $`k>\frac{9}{\log_{10}4}\approx14{,}9`$. Bastam 15.

## 6. Erros comuns

- **Concluir "é primo" com uma base.** O teste prova que é composto. Nunca prova que é primo.
- **Achar que o teste de composto revela os fatores.** Em geral, não.
- **Em Miller-Rabin, procurar 1 no meio da lista.** O que vale é 1 no **primeiro** termo ou $`-1`$ em **algum**.
- **Esquecer que $`-1`$ aparece como $`n-1`$.**
- **Repetir sempre as mesmas bases fixas** quando alguém pode ter escolhido $`n`$ para enganar. Sorteie.

## 7. Resumo

- Fermat: $`b^{n-1}\not\equiv1`$ prova que $`n`$ é composto.
- Pseudoprimos passam em uma base. Números de Carmichael passam em todas as primas com $`n`$.
- Miller-Rabin usa as raízes quadradas de 1. O erro cai para no máximo $`4^{-k}`$ com $`k`$ bases ao acaso.

## Questões

**Nível 1: conceitos**

1. $`2^{n-1}\bmod n`$ deu 1 para um certo $`n`$. O que se conclui? E se tivesse dado 17?
2. Escreva $`n-1=2^sd`$, com $`d`$ ímpar, para $`n=57`$, $`n=97`$ e $`n=1729`$.
3. Por que o teste de Fermat não vale a pena para $`n`$ par?

**Nível 2: aplicação**

4. Mostre que 91 é pseudoprimo para a base 3.
5. Mostre que 25 passa em Miller-Rabin na base 7, e que falha na base 2.
6. Aplique Miller-Rabin a 97 com base 5.
7. Mostre que 1105 é número de Carmichael, usando $`1105=5\cdot13\cdot17`$.

**Nível 3: demonstração**

8. (Metade do critério de Korselt) Prove que, se $`n`$ é produto de primos **distintos** $`p_1,\dots,p_k`$, com $`k\geq2`$, e $`p_i-1`$ divide $`n-1`$ para cada $`i`$, então $`n`$ é de Carmichael.
9. Prove que, se $`x^2\equiv1\pmod n`$ e $`x\not\equiv\pm1`$, então $`\text{mdc}(x-1,n)`$ é um fator próprio de $`n`$.
10. Prove que todo $`n`$ ímpar, com $`n>1`$, passa em Miller-Rabin na base $`n-1`$. (Por isso essa base não é usada.)

<details>
<summary><b>Gabarito comentado</b></summary>

1. Com 1, nada de certo: $`n`$ é primo ou pseudoprimo para a base 2. Com 17, $`n`$ não é primo.
2. $`56=2^3\cdot7`$; $`96=2^5\cdot3`$; $`1728=2^6\cdot27`$.
3. O único primo par é 2. Basta olhar o último algarismo.
4. $`3^6=729=8\cdot91+1\equiv1`$, e $`90=6\cdot15`$. Então $`3^{90}\equiv1`$. E $`91=7\cdot13`$.
5. $`24=2^3\cdot3`$. Base 7: $`7^3=343\equiv18`$; $`18^2=324\equiv24\equiv-1`$. Passa. Base 2: $`2^3=8`$; $`64\equiv14`$; $`14^2=196\equiv21`$. Nem 1, nem 24. Falha.
6. $`96=2^5\cdot3`$. $`5^3=125\equiv28`$; $`28^2=784\equiv8`$; $`64`$; $`64^2=4096\equiv22`$; $`22^2=484\equiv96\equiv-1`$. Passa (97 é primo).
7. $`1104=4\cdot276=12\cdot92=16\cdot69`$. Aplica-se a Questão 8.
8. Seja $`\text{mdc}(b,n)=1`$. Para cada $`i`$, $`p_i\nmid b`$, e $`b^{p_i-1}\equiv1\pmod{p_i}`$. Como $`(p_i-1)\mid(n-1)`$, $`b^{n-1}\equiv1\pmod{p_i}`$. Os $`p_i`$ são distintos, logo o produto deles divide $`b^{n-1}-1`$. E $`n`$ é composto, pois $`k\ge2`$.
9. $`n\mid(x-1)(x+1)`$. Seja $`g=\text{mdc}(x-1,n)`$. Se $`g=n`$, então $`x\equiv1`$. Se $`g=1`$, o lema de Euclides dá $`n\mid(x+1)`$, e $`x\equiv-1`$. Os dois casos estão excluídos.
10. $`n-1\equiv-1`$ e $`d`$ é ímpar: $`(-1)^d=-1`$. O primeiro termo já é $`-1`$.

</details>

## No computador

[`aula18.py`](aula18.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 17](../aula-17-teorema-fermat) | [Início](../README.md) | [Aula 19](../aula-19-teorema-euler)
