# Aula 10 – Divisibilidade e números primos

**Conteúdo:** divisibilidade, números primos, teorema fundamental da aritmética, infinitude dos primos, contagem de divisores, números perfeitos e primos de Mersenne.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- usar a definição e as propriedades da divisibilidade em demonstrações;
- fatorar um inteiro e contar seus divisores;
- demonstrar que há infinitos primos;
- relacionar números perfeitos e primos de Mersenne.

**Por que isso importa.** O RSA se apoia em um contraste: multiplicar dois primos grandes é fácil, e recuperar os primos a partir do produto é muito difícil. Os primos são a matéria-prima da criptografia de chave pública.

## 1. Divisibilidade

### Definição

Sejam $`a`$ e $`b`$ inteiros. Dizemos que $`a`$ **divide** $`b`$, e escrevemos $`a\mid b`$, se existe um inteiro $`c`$ com $`b=ac`$. Caso contrário, $`a\nmid b`$. Se $`a\mid b`$, então $`b`$ é **múltiplo** de $`a`$.

Exemplos: $`6\mid42`$; $`4\nmid21`$; $`n\mid0`$ para todo $`n`$, pois $`0=n\cdot0`$.

### Proposição 1

*Sejam $`a`$, $`b`$ e $`c`$ inteiros.*

1. *Se $`a\mid b`$ e $`b\mid c`$, então $`a\mid c`$.*
2. *Se $`c\mid a`$ e $`c\mid b`$, então $`c\mid(ma+nb)`$, para quaisquer inteiros $`m`$ e $`n`$.*
3. *Se $`a\mid b`$ e $`b\ne0`$, então $`|a|\le|b|`$.*

**Demonstração.** (1) $`b=ak`$ e $`c=bl`$ dão $`c=a(kl)`$. (2) $`a=ck`$ e $`b=cl`$ dão $`ma+nb=c(mk+nl)`$. (3) $`b=ak`$ com $`k\neq0`$, então $`|b|=|a||k|\ge|a|`$. $`\blacksquare`$

O item 2 é o mais usado. Um inteiro da forma $`ma+nb`$ chama-se **combinação linear** de $`a`$ e $`b`$.

## 2. Números primos

### Definição

Um inteiro $`p>1`$ é **primo** se seus únicos divisores positivos são 1 e $`p`$. Um inteiro maior que 1 que não é primo é **composto**. O número 1 não é primo nem composto.

Os primeiros primos são 2, 3, 5, 7, 11, 13, 17, 19, 23, 29. O 2 é o único par.

### Proposição 2

*Todo inteiro $`n>1`$ tem um divisor primo.*

**Demonstração.** Entre os divisores de $`n`$ maiores que 1, seja $`p`$ o menor. Se $`p`$ fosse composto, teria um divisor $`d`$ com $`1<d<p`$, e $`d`$ também dividiria $`n`$. Isso contraria a escolha de $`p`$. $`\blacksquare`$

### Teorema 1 (fundamental da aritmética)

*Todo inteiro $`n>1`$ se escreve como produto de primos, de modo único, a menos da ordem dos fatores:*

```math
n=p_1^{e_1}p_2^{e_2}\cdots p_k^{e_k},\qquad p_1<p_2<\cdots<p_k,\quad e_i\ge1 .
```

**Existência.** Se $`n`$ é primo, acabou. Se não, pela Proposição 2, $`n=p\,m`$ com $`p`$ primo e $`1<m<n`$. Repete-se com $`m`$. Como os números diminuem, o processo termina. A **unicidade** depende de um fato da Aula 12 e será provada lá.

É por causa da unicidade que se exclui o 1 dos primos: com ele, $`6=2\cdot3=1\cdot2\cdot3=1\cdot1\cdot2\cdot3`$.

### Teorema 2 (Euclides)

*Há infinitos números primos.*

**Demonstração.** Suponha que houvesse só $`p_1,\dots,p_k`$. Seja $`N=p_1p_2\cdots p_k+1`$. Pela Proposição 2, algum primo $`p`$ divide $`N`$. Se $`p`$ fosse um dos $`p_i`$, dividiria também $`N-1=p_1\cdots p_k`$ e, portanto, a diferença, que é 1. Impossível. Logo $`p`$ é um primo fora da lista. Contradição. $`\blacksquare`$

**Cuidado.** $`N`$ não precisa ser primo. $`2\cdot3\cdot5\cdot7\cdot11\cdot13+1=30031=59\cdot509`$. O que se garante é que os fatores são **novos**.

## 3. Contar e somar divisores

Se $`n=p_1^{e_1}\cdots p_k^{e_k}`$, um divisor positivo de $`n`$ tem a forma $`p_1^{f_1}\cdots p_k^{f_k}`$, com $`0\le f_i\le e_i`$. O número de divisores positivos é, então,

```math
d(n)=(e_1+1)(e_2+1)\cdots(e_k+1).
```

Para $`72=2^3\cdot3^2`$, são $`4\cdot3=12`$ divisores.

## 4. Números perfeitos e primos de Mersenne

Um inteiro positivo é **perfeito** se é igual à soma de seus divisores positivos menores que ele. $`6=1+2+3`$ e $`28=1+2+4+7+14`$ são perfeitos.

### Proposição 3 (Euclides)

*Se $`2^n-1`$ é primo, então $`2^{n-1}(2^n-1)`$ é perfeito.*

**Demonstração.** Seja $`q=2^n-1`$. Os divisores de $`2^{n-1}q`$ são $`1,2,\dots,2^{n-1}`$ e $`q,2q,\dots,2^{n-1}q`$. A soma de todos é $`(2^n-1)(1+q)=q\cdot2^n`$. Retirando o próprio número, sobra $`2^nq-2^{n-1}q=2^{n-1}q`$. $`\blacksquare`$

Euler provou a volta: todo perfeito **par** tem essa forma. Não se sabe se existe algum ímpar.

Primos da forma $`2^n-1`$ são os **primos de Mersenne**. Se $`2^n-1`$ é primo, então $`n`$ é primo (Questão 9). A volta é falsa: $`2^{11}-1=2047=23\cdot89`$. Existem testes rápidos para essa forma, e os maiores primos conhecidos são desse tipo. O recorde anunciado em outubro de 2024 foi $`2^{136\,279\,841}-1`$, com mais de 41 milhões de algarismos.

![Espiral de Ulam: os primos em destaque](figura-1.png)

Na figura, os inteiros são escritos em espiral, a partir do 1, no centro. Os primos parecem se alinhar em diagonais, um comportamento ainda não explicado por completo.

## 5. Exemplos resolvidos

**Exemplo 1 (definição).** Mostre que, se $`7\mid a`$ e $`7\mid b`$, então $`7\mid(3a-5b)`$.

É a Proposição 1, item 2, com $`m=3`$ e $`n=-5`$.

**Exemplo 2 (fatoração).** Fatore 2520.

$`2520=2\cdot1260=2^2\cdot630=2^3\cdot315=2^3\cdot3^2\cdot35=2^3\cdot3^2\cdot5\cdot7`$.

**Exemplo 3 (divisores).** Quantos divisores positivos tem 2520?

$`(3+1)(2+1)(1+1)(1+1)=48`$.

**Exemplo 4 (perfeito).** Verifique que 496 é perfeito.

$`496=2^4\cdot31`$ e $`31=2^5-1`$ é primo. Pela Proposição 3, é perfeito. A soma direta confirma: $`1+2+4+8+16+31+62+124+248=496`$.

**Exemplo 5 (número novo).** Use a ideia de Euclides com a lista 2, 3, 7. Que primo aparece?

$`2\cdot3\cdot7+1=43`$, que é primo e não está na lista.

**Exemplo 6 (quadrados perfeitos).** Para que $`n`$ o número $`d(n)`$ é ímpar?

Um produto é ímpar quando todos os fatores são. Então cada $`e_i+1`$ é ímpar, e cada $`e_i`$, par. São os quadrados perfeitos.

**Exemplo 7 (multiplicar é fácil).** Os primos 7919 e 7907 têm produto 62 615 533. Compare o trabalho de multiplicar com o de fatorar.

A multiplicação leva segundos. Para fatorar 62 615 533 à mão, seria preciso testar os primos até 7907: quase mil divisões. O número tem só 8 algarismos, e os do RSA têm mais de 600.

## 6. Erros comuns

- **Confundir $`a\mid b`$ com $`\frac ab`$.** O primeiro é uma afirmação. O segundo é um número.
- **Inverter a ordem:** $`3\mid12`$, e não $`12\mid3`$.
- **Dizer que 1 é primo.**
- **Concluir que $`p_1\cdots p_k+1`$ é sempre primo.**
- **Esquecer o "+1" ao contar divisores.**

## 7. Resumo

- $`a\mid b`$ quando $`b=ac`$. Divisores comuns passam para combinações lineares.
- Todo $`n>1`$ é produto único de primos.
- Há infinitos primos.
- $`d(n)=\prod(e_i+1)`$.

## Questões

**Nível 1: conceitos**

1. Verdadeiro ou falso: (a) $`0\mid5`$; (b) $`5\mid0`$; (c) se $`a\mid bc`$, então $`a\mid b`$ ou $`a\mid c`$; (d) todo primo é ímpar.
2. Fatore 360 e 1001.
3. Quantos divisores positivos têm 360 e 1001?

**Nível 2: aplicação**

4. Verifique que 8128 é perfeito, usando a Proposição 3.
5. Ache o menor inteiro positivo com exatamente 10 divisores positivos.
6. Escreva os cinco primeiros pares de primos gêmeos (primos que diferem de 2).
7. Se $`n\mid(5n+12)`$, quais são os valores positivos possíveis de $`n`$?

**Nível 3: demonstração**

8. Prove que, entre $`n`$, $`n+2`$ e $`n+4`$, um é múltiplo de 3. Conclua que 3, 5 e 7 são os únicos primos "trigêmeos" dessa forma.
9. Prove que, se $`2^n-1`$ é primo, então $`n`$ é primo. (Use $`x^b-1=(x-1)(x^{b-1}+\cdots+1)`$.)
10. Prove que existem 100 inteiros consecutivos, todos compostos.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falso: $`0\cdot c=0\ne5`$. (b) Verdadeiro. (c) Falso: $`6\mid4\cdot3`$, mas $`6\nmid4`$ e $`6\nmid3`$. (d) Falso: 2 é primo.
2. $`360=2^3\cdot3^2\cdot5`$. $`1001=7\cdot11\cdot13`$.
3. $`4\cdot3\cdot2=24`$ e $`2\cdot2\cdot2=8`$.
4. $`8128=2^6\cdot127`$ e $`127=2^7-1`$ é primo.
5. $`10=10\cdot1=5\cdot2`$. As formas são $`p^9`$ e $`p^4q`$. Os menores são $`2^9=512`$ e $`2^4\cdot3=48`$. A resposta é 48.
6. (3, 5), (5, 7), (11, 13), (17, 19) e (29, 31).
7. $`n\mid5n`$, então $`n\mid12`$: 1, 2, 3, 4, 6 e 12.
8. Os restos de $`n`$, $`n+2`$ e $`n+4`$ na divisão por 3 são os de $`n`$, $`n+2`$ e $`n+1`$, todos diferentes. Um deles é zero. Se os três são primos, o múltiplo de 3 é o próprio 3. Como 1 não é primo, $`n=3`$.
9. Se $`n=ab`$, com $`a,b>1`$, tome $`x=2^a`$: $`2^{ab}-1=(2^a-1)(\cdots)`$. Como $`1<2^a-1<2^n-1`$, o número é composto. (E $`n=1`$ dá $`2^1-1=1`$, que não é primo.)
10. Tome $`101!+2,\,101!+3,\dots,101!+101`$. Para $`2\le k\le101`$, $`k`$ divide $`101!`$ e, portanto, $`101!+k`$, que é maior que $`k`$.

</details>

## No computador

[`aula10.py`](aula10.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 9](../aula-09-atualidade) | [Início](../README.md) | [Aula 11](../aula-11-algoritmo-divisao)
