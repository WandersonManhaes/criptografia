# Aula 15 – Operações com classes de congruência

**Conteúdo:** relações, relações de equivalência, partições, classes de congruência, conjunto dos inteiros módulo n, tabelas de operação e divisores de zero.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- verificar se uma relação é reflexiva, simétrica e transitiva;
- demonstrar que as classes de equivalência formam uma partição;
- operar em $`\mathbb Z_n`$ e justificar que as operações estão bem definidas;
- reconhecer divisores de zero.

**Por que isso importa.** Na Aula 14, trabalhamos com inteiros e reduzimos. Aqui o ponto de vista muda: criamos um conjunto **finito**, com $`n`$ elementos, e fazemos contas dentro dele. É nesses conjuntos que as cifras modernas operam.

## 1. Relações

### Definição

Uma **relação** em um conjunto $`S`$ é um subconjunto $`R`$ de $`S\times S`$. Escrevemos $`a\,R\,b`$ quando $`(a,b)\in R`$. Ela é

- **reflexiva**, se $`a\,R\,a`$ para todo $`a\in S`$;
- **simétrica**, se $`a\,R\,b`$ implica $`b\,R\,a`$;
- **transitiva**, se $`a\,R\,b`$ e $`b\,R\,c`$ implicam $`a\,R\,c`$.

Uma relação com as três propriedades é uma **relação de equivalência**.

| Relação | Reflexiva | Simétrica | Transitiva |
|---|---|---|---|
| $`=`$ em $`\mathbb Z`$ | sim | sim | sim |
| $`\le`$ em $`\mathbb Z`$ | sim | não | sim |
| $`\ne`$ em $`\mathbb Z`$ | não | sim | não |
| $`\mid`$ nos positivos | sim | não | sim |

### Proposição 1

*A congruência módulo $`n`$ é uma relação de equivalência em $`\mathbb Z`$.*

**Demonstração.** *Reflexiva:* $`n\mid0=a-a`$. *Simétrica:* se $`n\mid(a-b)`$, então $`n\mid-(a-b)=b-a`$. *Transitiva:* se $`n\mid(a-b)`$ e $`n\mid(b-c)`$, então $`n`$ divide a soma, $`a-c`$. $`\blacksquare`$

## 2. Classes e partições

Dada uma relação de equivalência $`\sim`$ em $`S`$, a **classe** de $`a`$ é $`\bar a=\lbrace x\in S : x\sim a\rbrace`$. Qualquer elemento da classe é um **representante**.

### Teorema 1

*Duas classes são iguais ou disjuntas. Logo as classes de equivalência formam uma partição de $`S`$: subconjuntos não vazios, disjuntos, cuja união é $`S`$.*

**Demonstração.** Cada $`a`$ está em $`\bar a`$, pela reflexiva. Então nenhuma classe é vazia, e a união é $`S`$. Suponha que $`\bar a`$ e $`\bar b`$ tenham um elemento comum $`c`$. De $`c\sim a`$ e $`c\sim b`$ vem $`a\sim b`$. Se $`x\in\bar a`$, então $`x\sim a\sim b`$, e $`x\in\bar b`$. Assim $`\bar a\subset\bar b`$ e, por simetria, $`\bar b\subset\bar a`$. $`\blacksquare`$

## 3. O conjunto dos inteiros módulo $`n`$

Para a congruência módulo $`n`$, a classe de $`a`$ é

```math
\bar a=\lbrace a+kn : k\in\mathbb Z\rbrace .
```

Módulo 3, são três classes: $`\bar0=\lbrace\dots,-3,0,3,6,\dots\rbrace`$, $`\bar1=\lbrace\dots,-2,1,4,7,\dots\rbrace`$ e $`\bar2=\lbrace\dots,-1,2,5,8,\dots\rbrace`$.

### Proposição 2

*$`\mathbb Z_n=\lbrace\bar0,\bar1,\dots,\overline{n-1}\rbrace`$, com exatamente $`n`$ elementos.*

**Demonstração.** Todo $`a`$ é congruente ao seu resto, que está entre 0 e $`n-1`$. E dois restos diferentes não são congruentes. $`\blacksquare`$

## 4. Operações

Definimos $`\bar a+\bar b=\overline{a+b}`$ e $`\bar a\cdot\bar b=\overline{ab}`$.

**Há algo a verificar.** A definição usa representantes. O resultado mudaria com outra escolha? Não: se $`\bar a=\bar{a'}`$ e $`\bar b=\bar{b'}`$, a Proposição 2 da Aula 14 dá $`a+b\equiv a'+b'`$ e $`ab\equiv a'b'`$. As operações estão **bem definidas**.

As propriedades dos inteiros passam para as classes: associativa, comutativa, distributiva, elementos neutros $`\bar0`$ e $`\bar1`$, e oposto $`-\bar a=\overline{n-a}`$. Um conjunto com duas operações assim chama-se **anel**.

**Uma que não passa.** Em $`\mathbb Z`$, produto zero exige fator zero. Em $`\mathbb Z_6`$, $`\bar2\cdot\bar3=\bar0`$. Um elemento $`\bar a\neq\bar0`$ é **divisor de zero** se existe $`\bar b\ne\bar0`$ com $`\bar a\bar b=\bar0`$.

### Proposição 3

*Se $`p`$ é primo, $`\mathbb Z_p`$ não tem divisores de zero. Se $`n>1`$ é composto, $`\mathbb Z_n`$ tem.*

**Demonstração.** $`\bar a\bar b=\bar0`$ em $`\mathbb Z_p`$ significa $`p\mid ab`$. Pelo lema de Euclides, $`p\mid a`$ ou $`p\mid b`$. Se $`n=ab`$, com $`1<a,b<n`$, então $`\bar a\bar b=\bar0`$, sem fatores nulos. $`\blacksquare`$

![Tabelas de multiplicação em Z7 e em Z12](figura-1.png)

As cores indicam o valor do produto. Em $`\mathbb Z_7`$, cada linha não nula traz **todos** os elementos, e o zero só aparece nas bordas. Em $`\mathbb Z_{12}`$, há linhas com repetições e zeros no interior. A linha do 5, porém, traz todos. A explicação vem na Aula 16.

## 5. Exemplos resolvidos

**Exemplo 1 (relação).** Em $`S=\lbrace1,2,3\rbrace`$, seja $`R=\lbrace(1,1),(2,2),(3,3),(1,2),(2,1)\rbrace`$. É de equivalência? Quais são as classes?

Tem os pares $`(a,a)`$; $`(1,2)`$ e $`(2,1)`$ estão; a transitividade se verifica. Classes: $`\lbrace1,2\rbrace`$ e $`\lbrace3\rbrace`$.

**Exemplo 2 (falha a transitiva).** Em $`\mathbb Z`$, seja $`a\sim b`$ se $`|a-b|\le1`$. É de equivalência?

Não: $`1\sim2`$ e $`2\sim3`$, mas $`|1-3|=2`$.

**Exemplo 3 (classe).** Dê três representantes de $`\bar4`$ em $`\mathbb Z_{11}`$, um deles negativo.

4, 15 e $`-7`$.

**Exemplo 4 (tabela).** Monte a tabela de multiplicação de $`\mathbb Z_4`$, sem a linha e a coluna do zero.

| $`\cdot`$ | 1 | 2 | 3 |
|---|---|---|---|
| **1** | 1 | 2 | 3 |
| **2** | 2 | 0 | 2 |
| **3** | 3 | 2 | 1 |

O 2 é divisor de zero.

**Exemplo 5 (equação em $`\mathbb Z_n`$).** Resolva $`x^2=\bar1`$ em $`\mathbb Z_8`$.

$`1^2=1`$, $`3^2=9`$, $`5^2=25`$ e $`7^2=49`$ deixam resto 1. São **quatro** soluções: 1, 3, 5 e 7. Uma equação de grau 2 pode ter mais de duas soluções quando $`n`$ é composto.

**Exemplo 6 (sem solução).** Mostre que $`x^2+y^2=1\,000\,003`$ não tem solução inteira.

Módulo 4, quadrados são 0 ou 1. A soma de dois é 0, 1 ou 2. Mas $`1\,000\,003\equiv3\pmod4`$.

**Exemplo 7 (definição ruim).** Alguém define $`f:\mathbb Z_5\to\mathbb Z_3`$ por $`f(\bar a)=\bar a`$. O que há de errado?

$`\bar1=\bar6`$ em $`\mathbb Z_5`$, mas $`1\equiv1`$ e $`6\equiv0\pmod3`$. O valor depende do representante. A função não está bem definida.

## 6. Erros comuns

- **Tratar $`\bar a`$ como um número.** É um conjunto infinito. O número é só um representante.
- **Concluir, sem $`n`$ primo,** que $`\bar a\bar b=\bar0`$ dá $`\bar a=\bar0`$ ou $`\bar b=\bar0`$.
- **Definir algo por representantes sem verificar a independência.**
- **Achar que simétrica e transitiva implicam reflexiva.** Ver a Questão 8.

## 7. Resumo

- Relação de equivalência: reflexiva, simétrica e transitiva. As classes formam uma partição.
- $`\mathbb Z_n`$ tem $`n`$ classes, com soma e produto bem definidos.
- $`\mathbb Z_n`$ tem divisores de zero exatamente quando $`n>1`$ é composto.

## Questões

**Nível 1: conceitos**

1. Em $`\lbrace1,2,3,4\rbrace`$, classifique $`R=\lbrace(1,2),(1,3),(2,2),(2,3)\rbrace`$ quanto às três propriedades.
2. Calcule em $`\mathbb Z_{10}`$: $`\bar7+\bar8`$, $`\bar7\cdot\bar8`$ e $`-\bar3`$.
3. Liste os divisores de zero de $`\mathbb Z_{12}`$.

**Nível 2: aplicação**

4. Monte as tabelas de soma e de multiplicação de $`\mathbb Z_3`$.
5. Resolva $`x^2=\bar4`$ em $`\mathbb Z_{15}`$.
6. Resolva $`x^2+x=\bar0`$ em $`\mathbb Z_6`$.
7. Quantas relações de equivalência há em um conjunto de 3 elementos?

**Nível 3: demonstração**

8. Dê uma relação simétrica e transitiva que não seja reflexiva, e ache o erro em: de $`a\sim b`$ vem $`b\sim a`$; logo $`a\sim a`$.
9. Prove que, se $`p`$ é primo, $`x^2=\bar1`$ em $`\mathbb Z_p`$ só tem as soluções $`\bar1`$ e $`-\bar1`$.
10. Prove que $`n`$ e a soma de seus algarismos estão na mesma classe em $`\mathbb Z_9`$, e conclua que somar algarismos repetidamente leva, para $`n>0`$ não múltiplo de 9, ao resto por 9.

<details>
<summary><b>Gabarito comentado</b></summary>

1. Não reflexiva: falta $`(1,1)`$. Não simétrica: $`(1,2)`$, mas não $`(2,1)`$. Transitiva: os encadeamentos $`(1,2),(2,2)`$; $`(1,2),(2,3)`$; $`(2,2),(2,3)`$ dão pares que estão em $`R`$.
2. $`\bar5`$, $`\bar6`$ e $`\bar7`$.
3. $`\bar2,\bar3,\bar4,\bar6,\bar8,\bar9`$ e $`\overline{10}`$.
4. Soma: linhas 0 1 2; 1 2 0; 2 0 1. Multiplicação: 0 0 0; 0 1 2; 0 2 1.
5. 2, 7, 8 e 13.
6. $`x(x+1)=0`$: 0, 2, 3 e 5.
7. Uma para cada partição: uma com 3 classes, três com 2 classes e uma com 1 classe. São 5.
8. Em $`\lbrace1,2\rbrace`$, $`R=\lbrace(1,1)\rbrace`$. O argumento supõe que exista algum $`b`$ com $`a\sim b`$, e isso pode não acontecer: aqui, 2 não se relaciona com ninguém.
9. $`(x-1)(x+1)=0`$ em $`\mathbb Z_p`$. Pela Proposição 3, um dos fatores é zero.
10. $`10^i\equiv1\pmod9`$, então $`n\equiv s(n)`$. Cada soma mantém a classe e, enquanto há mais de um algarismo, diminui o número. No fim, sobra um algarismo de 1 a 9 na classe de $`n`$. Se $`9\nmid n`$, ele está entre 1 e 8 e é o resto.

</details>

## No computador

[`aula15.py`](aula15.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 14](../aula-14-aritmetica-modular) | [Início](../README.md) | [Aula 16](../aula-16-divisao-modular)
