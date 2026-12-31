# Aula 12 – Algoritmo de Euclides

**Conteúdo:** algoritmo de Euclides, versão estendida, lema de Euclides, unicidade da fatoração, equações diofantinas lineares e eficiência do algoritmo.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- calcular o mdc por divisões sucessivas e justificar o método;
- escrever o mdc como combinação linear com o algoritmo estendido;
- demonstrar o lema de Euclides e a unicidade da fatoração;
- resolver equações da forma $`ax+by=c`$ em inteiros;
- explicar por que o algoritmo é rápido mesmo com números enormes.

## 1. A ideia

### Lema 1

*Se $`a=bq+r`$, então $`\text{mdc}(a,b)=\text{mdc}(b,r)`$.*

**Demonstração.** Se $`c`$ divide $`b`$ e $`r`$, divide $`bq+r=a`$. Se $`c`$ divide $`a`$ e $`b`$, divide $`a-bq=r`$. Logo os pares $`(a,b)`$ e $`(b,r)`$ têm **os mesmos divisores comuns** e, portanto, o mesmo maior deles. $`\blacksquare`$

O lema troca um par por outro menor. Repetindo, chega-se a resto zero, e $`\text{mdc}(d,0)=d`$.

### Algoritmo de Euclides

> Divida $`a`$ por $`b`$. Troque $`(a,b)`$ por $`(b,r)`$. Repita até o resto ser 0. O **último resto não nulo** é o mdc.

Os restos são inteiros não negativos e diminuem a cada passo. Logo o processo sempre termina.

Está nos *Elementos*, por volta de 300 a.C., e é um dos algoritmos mais antigos ainda em uso.

**Um caso.** $`\text{mdc}(252,198)`$:

```math
252=198\cdot1+54,\quad198=54\cdot3+36,\quad54=36\cdot1+18,\quad36=18\cdot2+0 .
```

O mdc é 18.

![Euclides com quadrados: 252 por 198](figura-1.png)

**Com quadrados.** Retire de um retângulo $`252\times198`$ o maior quadrado possível e repita com o que sobra. O lado do último quadrado, 18, é o do maior quadrado que ladrilha o retângulo inteiro.

## 2. O algoritmo estendido

Além do mdc, queremos $`x`$ e $`y`$ com $`ax+by=\text{mdc}(a,b)`$. Basta carregar, para cada resto, os coeficientes. Comece com

```math
a=a\cdot1+b\cdot0,\qquad b=a\cdot0+b\cdot1,
```

e aplique às linhas de coeficientes **a mesma conta** feita com os restos: linha nova = penúltima − $`q`$ × última.

| resto | $`q`$ | $`x`$ | $`y`$ |
|---|---|---|---|
| 252 | | 1 | 0 |
| 198 | | 0 | 1 |
| 54 | 1 | 1 | −1 |
| 36 | 3 | −3 | 4 |
| 18 | 1 | 4 | −5 |

Conferindo: $`252\cdot4+198\cdot(-5)=1008-990=18`$.

Em cada linha vale $`252x+198y=\text{resto}`$. Isso permite achar um erro no meio da conta.

## 3. O lema de Euclides e a fatoração única

### Teorema 1 (lema de Euclides)

*Se $`a\mid bc`$ e $`\text{mdc}(a,b)=1`$, então $`a\mid c`$. Em particular, se um primo $`p`$ divide $`bc`$, então $`p\mid b`$ ou $`p\mid c`$.*

**Demonstração.** Existem $`x`$ e $`y`$ com $`ax+by=1`$. Multiplicando por $`c`$: $`acx+bcy=c`$. O número $`a`$ divide as duas parcelas, logo divide $`c`$. Se $`p`$ é primo e $`p\nmid b`$, então $`\text{mdc}(p,b)=1`$, e $`p\mid c`$. $`\blacksquare`$

**Unicidade da fatoração (Aula 10).** Suponha $`p_1p_2\cdots p_k=q_1q_2\cdots q_m`$, com todos primos. O primo $`p_1`$ divide o produto da direita, logo divide algum $`q_j`$ e, como $`q_j`$ é primo, $`p_1=q_j`$. Cancele os dois e repita. No fim, os fatores são os mesmos. $`\blacksquare`$

## 4. Equações $`ax+by=c`$

### Teorema 2

*Sejam $`a`$ e $`b`$ não nulos e $`d=\text{mdc}(a,b)`$. A equação $`ax+by=c`$ tem solução em inteiros se, e somente se, $`d\mid c`$. Se $`(x_0,y_0)`$ é uma solução, todas são*

```math
x=x_0+\frac bd\,t,\qquad y=y_0-\frac ad\,t,\qquad t\in\mathbb Z .
```

**Demonstração.** A condição de existência é o Corolário da Aula 11. Substituindo, vê-se que os pares dados são soluções. Reciprocamente, se $`(x,y)`$ é solução, $`a(x-x_0)=b(y_0-y)`$. Dividindo por $`d`$, $`\frac ad(x-x_0)=\frac bd(y_0-y)`$. Como $`\frac ad`$ e $`\frac bd`$ são primos entre si, o Teorema 1 dá $`\frac bd\mid(x-x_0)`$. Logo $`x-x_0=\frac bdt`$, e então $`y_0-y=\frac adt`$. $`\blacksquare`$

## 5. Por que é rápido

### Proposição 1

*Se $`a\geq b>0`$ e $`r`$ é o resto de $`a`$ por $`b`$, então $`r<\frac a2`$.*

**Demonstração.** Se $`b\le\frac a2`$, então $`r<b\le\frac a2`$. Se $`b>\frac a2`$, o quociente é 1, e $`r=a-b<\frac a2`$. $`\blacksquare`$

A cada **dois** passos, o maior número cai para menos da metade, isto é, perde pelo menos um bit. Para números de 2048 bits, são no máximo cerca de 4096 divisões, um instante para o computador. Pela fatoração, seria inviável.

O teorema de Lamé (1844) diz mais: o número de divisões é no máximo 5 vezes o número de algarismos do menor. O pior caso são números de Fibonacci consecutivos.

## 6. Exemplos resolvidos

**Exemplo 1 (mdc).** Calcule $`\text{mdc}(1071,462)`$.

$`1071=462\cdot2+147`$; $`462=147\cdot3+21`$; $`147=21\cdot7+0`$. O mdc é 21.

**Exemplo 2 (estendido).** Escreva 21 como combinação de 1071 e 462.

$`147=1071-2\cdot462`$. $`21=462-3\cdot147=462-3(1071-2\cdot462)=1071\cdot(-3)+462\cdot7`$.

**Exemplo 3 (primos entre si).** Mostre que $`\text{mdc}(5n+3,3n+2)=1`$ para todo $`n`$.

$`3(5n+3)-5(3n+2)=-1`$. Um divisor comum positivo divide 1.

**Exemplo 4 (diofantina).** Resolva $`1071x+462y=42`$.

$`21\mid42`$. Multiplicando o Exemplo 2 por 2: $`x_0=-6`$, $`y_0=14`$. Geral: $`x=-6+22t`$, $`y=14-51t`$.

**Exemplo 5 (problema com contexto).** De quantos modos se pagam 100 reais com notas de 20 e de 50?

$`20x+50y=100`$ equivale a $`2x+5y=10`$. Uma solução é $`(5,0)`$. Geral: $`x=5-5t`$, $`y=2t`$. Com $`x,y\ge0`$: $`t=0`$ e $`t=1`$. São dois modos: cinco de 20, ou duas de 50.

**Exemplo 6 (sem solução).** Selos de 6 e de 15 centavos podem somar 1 real?

$`\text{mdc}(6,15)=3`$ e $`3\nmid100`$. Não.

**Exemplo 7 (pior caso).** Conte as divisões em $`\text{mdc}(89,55)`$.

89, 55, 34, 21, 13, 8, 5, 3, 2, 1, 0: são 9 divisões. São números de Fibonacci, e todos os quocientes são 1, menos o último.

## 7. Erros comuns

- **Dar como mdc o resto 0, ou o último quociente.** É o último resto **não nulo**.
- **Errar sinais na substituição de volta.** A tabela com $`ax+by=\text{resto}`$ em cada linha evita isso.
- **Usar $`x_0+bt`$ quando $`d>1`$.** O passo é $`\frac bd`$; com $`bt`$, perdem-se soluções.
- **Aplicar o lema de Euclides sem $`\text{mdc}(a,b)=1`$.** $`6\mid4\cdot3`$, mas $`6\nmid4`$ e $`6\nmid3`$.

## 8. Resumo

- $`\text{mdc}(a,b)=\text{mdc}(b,a\bmod b)`$.
- O estendido acha $`x`$ e $`y`$ com $`ax+by=\text{mdc}(a,b)`$.
- Um primo que divide um produto divide um dos fatores.
- $`ax+by=c`$ tem solução se, e somente se, $`\text{mdc}(a,b)\mid c`$.
- O algoritmo é rápido: o tempo cresce com o número de algarismos, e não com o tamanho do número.

## Questões

**Nível 1: conceitos**

1. Calcule por Euclides: (a) $`\text{mdc}(143,77)`$; (b) $`\text{mdc}(1024,1000)`$; (c) $`\text{mdc}(391,299)`$.
2. Calcule $`\text{mmc}(143,77)`$ sem fatorar.
3. Por que o algoritmo sempre termina?

**Nível 2: aplicação**

4. Escreva $`\text{mdc}(35,65)`$ e $`\text{mdc}(15,23)`$ como combinações lineares.
5. Resolva em inteiros $`12x+18y=30`$ e liste as soluções com $`0\le x\le6`$.
6. Um cinema cobra 14 reais a meia e 28 a inteira. A bilheteria registrou 1.000 reais. É possível?
7. Com uma balança de dois pratos e muitas massas de 9 g e de 13 g, como pesar 1 g?

**Nível 3: demonstração**

8. Prove que $`\sqrt2`$ não é racional, usando o lema de Euclides.
9. Prove que, se $`a\mid c`$, $`b\mid c`$ e $`\text{mdc}(a,b)=1`$, então $`ab\mid c`$.
10. Sejam $`F_1=F_2=1`$ e $`F_{n+1}=F_n+F_{n-1}`$. Prove que dois números de Fibonacci consecutivos são primos entre si.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) 11. (b) 8. (c) 23.
2. $`143\cdot77/11=1001`$.
3. Os restos são inteiros não negativos estritamente decrescentes, e uma sequência assim não pode ser infinita.
4. $`5=35\cdot2+65\cdot(-1)`$. $`1=15\cdot(-3)+23\cdot2`$.
5. $`d=6`$, equação $`2x+3y=5`$, solução $`(1,1)`$. Geral: $`x=1+3t`$, $`y=1-2t`$. Com $`0\le x\le6`$: $`(1,1)`$ e $`(4,-1)`$.
6. Não. $`\text{mdc}(14,28)=14`$ e $`1000=14\cdot71+6`$.
7. $`9\cdot3-13\cdot2=1`$: três massas de 9 g em um prato; o objeto de 1 g e duas de 13 g no outro.
8. Se $`\sqrt2=\frac ab`$, com $`\text{mdc}(a,b)=1`$, então $`a^2=2b^2`$. Logo $`2\mid a\cdot a`$ e $`2\mid a`$. Com $`a=2k`$, $`4k^2=2b^2`$, ou $`b^2=2k^2`$, e $`2\mid b`$. Contradição.
9. $`c=ak`$. Como $`b\mid ak`$ e $`\text{mdc}(a,b)=1`$, $`b\mid k`$. Então $`k=bm`$ e $`c=abm`$.
10. $`\text{mdc}(F_{n+1},F_n)=\text{mdc}(F_n+F_{n-1},F_n)=\text{mdc}(F_n,F_{n-1})`$, pelo Lema 1. Repetindo, chega-se a $`\text{mdc}(F_2,F_1)=1`$.

</details>

## No computador

[`aula12.py`](aula12.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 11](../aula-11-algoritmo-divisao) | [Início](../README.md) | [Aula 13](../aula-13-crivo-primos)
