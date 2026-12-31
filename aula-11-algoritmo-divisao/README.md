# Aula 11 – Algoritmo da divisão, mdc e mmc

**Conteúdo:** algoritmo da divisão, quociente e resto, máximo divisor comum, combinação linear, inteiros primos entre si e mínimo múltiplo comum.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- dividir inteiros, inclusive negativos, com resto não negativo;
- demonstrar a existência e a unicidade do quociente e do resto;
- calcular mdc e mmc pela definição e pela fatoração;
- usar o fato de que o mdc é combinação linear.

## 1. A divisão com resto

### Teorema 1 (algoritmo da divisão)

*Dados inteiros $`a`$ e $`b`$, com $`b>0`$, existe um único par de inteiros $`q`$ e $`r`$ tais que*

```math
a=bq+r,\qquad 0\le r<b .
```

$`q`$ é o **quociente** e $`r`$ é o **resto**, também escrito $`a\bmod b`$. Apesar do nome, é um teorema, e não um algoritmo.

**Demonstração.** *Existência.* Seja $`bq`$ o maior múltiplo de $`b`$ que não passa de $`a`$. Então $`bq\le a<b(q+1)`$. Tomando $`r=a-bq`$, temos $`0\le r<b`$.

*Unicidade.* Suponha $`a=bq+r=bq'+r'`$, com $`0\le r,r'<b`$. Subtraindo, $`b(q-q')=r'-r`$. Logo $`b`$ divide $`r'-r`$. Mas $`-b<r'-r<b`$, e o único múltiplo de $`b`$ nesse intervalo é 0. Então $`r=r'`$ e, como $`b\neq0`$, $`q=q'`$. $`\blacksquare`$

**Números negativos.** O resto nunca é negativo. Para $`-17`$ dividido por 5: $`-17=5\cdot(-4)+3`$, com $`q=-4`$ e $`r=3`$. O maior múltiplo de 5 que não passa de $`-17`$ é $`-20`$, e não $`-15`$.

Em Python, `-17 % 5` dá 3, como aqui. Em C e Java, a mesma expressão dá $`-2`$: é preciso corrigir somando 5.

![A divisão com resto na reta](figura-1.png)

## 2. Máximo divisor comum

### Definição (mdc)

Sejam $`a`$ e $`b`$ inteiros, não ambos nulos. O $`\text{mdc}(a,b)`$ é o maior inteiro que divide $`a`$ e $`b`$.

Os divisores de 30 são 1, 2, 3, 5, 6, 10, 15, 30. Os de 24 são 1, 2, 3, 4, 6, 8, 12, 24. Os comuns são 1, 2, 3 e 6, e $`\text{mdc}(30,24)=6`$.

O sinal não importa: $`\text{mdc}(-12,18)=6`$. E $`\text{mdc}(a,0)=|a|`$, se $`a\ne0`$.

### Teorema 2 (Bézout)

*Se $`d=\text{mdc}(a,b)`$, existem inteiros $`x`$ e $`y`$ tais que $`d=ax+by`$. Além disso, $`d`$ é o menor inteiro positivo dessa forma.*

**Demonstração.** Seja $`S`$ o conjunto dos inteiros positivos da forma $`ax+by`$. Ele não é vazio, pois contém $`a^2+b^2`$. Seja $`s=ax_0+by_0`$ o menor elemento.

*$`s`$ divide $`a`$.* Divida: $`a=sq+r`$, com $`0\le r<s`$. Então $`r=a-sq=a(1-qx_0)+b(-qy_0)`$ também é combinação linear. Se fosse $`r>0`$, estaria em $`S`$ e seria menor que $`s`$. Logo $`r=0`$. Do mesmo modo, $`s`$ divide $`b`$. Assim, $`s`$ é divisor comum, e $`s\le d`$.

*$`d\le s`$.* Como $`d`$ divide $`a`$ e $`b`$, divide $`s`$ (Aula 10). Então $`d\le s`$. Portanto $`s=d`$. $`\blacksquare`$

### Corolário

1. *Todo divisor comum de $`a`$ e $`b`$ divide $`\text{mdc}(a,b)`$.*
2. *Os inteiros da forma $`ax+by`$ são exatamente os múltiplos de $`\text{mdc}(a,b)`$.*

**Demonstração.** (1) Se $`c`$ divide $`a`$ e $`b`$, divide $`ax+by=d`$. (2) $`d`$ divide toda combinação. E todo múltiplo $`kd=a(kx)+b(ky)`$ é combinação. $`\blacksquare`$

O teorema garante que $`x`$ e $`y`$ existem. **Como achá-los** é o tema da Aula 12.

### Primos entre si

$`a`$ e $`b`$ são **primos entre si** se $`\text{mdc}(a,b)=1`$. Nenhum dos dois precisa ser primo: 8 e 15 são primos entre si. Pelo Teorema 2, isso equivale a existirem $`x`$ e $`y`$ com $`ax+by=1`$.

### Proposição 1

*Se $`d=\text{mdc}(a,b)`$, então $`\text{mdc}\left(\frac ad,\frac bd\right)=1`$.*

**Demonstração.** De $`ax+by=d`$, dividindo por $`d`$: $`\frac adx+\frac bdy=1`$. $`\blacksquare`$

## 3. Mínimo múltiplo comum

O $`\text{mmc}(a,b)`$, para $`a,b>0`$, é o menor inteiro **positivo** múltiplo dos dois.

### Pela fatoração

Escreva $`a`$ e $`b`$ com os mesmos primos, usando expoente zero quando preciso. No mdc, tomam-se os **menores** expoentes. No mmc, os **maiores**.

Para $`360=2^3\cdot3^2\cdot5`$ e $`84=2^2\cdot3\cdot7`$: o mdc é $`2^2\cdot3=12`$, e o mmc, $`2^3\cdot3^2\cdot5\cdot7=2520`$.

### Proposição 2

*Se $`a,b>0`$, então $`\text{mdc}(a,b)\cdot\text{mmc}(a,b)=ab`$.*

**Demonstração.** Para cada primo, o menor expoente mais o maior é a soma dos dois. $`\blacksquare`$

**Limite prático.** Fatorar é inviável para números grandes. O método da próxima aula calcula o mdc **sem fatorar**, e é por isso que ele serve à criptografia.

## 4. Exemplos resolvidos

**Exemplo 1 (divisão).** Ache $`q`$ e $`r`$ para $`a=1234`$ e $`b=37`$.

$`37\cdot33=1221`$. $`q=33`$ e $`r=13`$.

**Exemplo 2 (negativo).** Idem, para $`a=-100`$ e $`b=7`$.

$`-100=7\cdot(-15)+5`$. $`q=-15`$ e $`r=5`$.

**Exemplo 3 (paridade e quadrados).** Mostre que o quadrado de um inteiro deixa resto 0 ou 1 na divisão por 4.

$`n=2k`$ dá $`n^2=4k^2`$, resto 0. $`n=2k+1`$ dá $`n^2=4(k^2+k)+1`$, resto 1.

**Exemplo 4 (combinação).** Escreva $`\text{mdc}(50,30)`$ como combinação linear.

$`10=50\cdot(-1)+30\cdot2`$.

**Exemplo 5 (existe solução?).** Há inteiros com $`6x+15y=20`$? E com $`6x+15y=21`$?

$`\text{mdc}(6,15)=3`$. Como $`3\nmid20`$, não há no primeiro caso. Como $`3\mid21`$, há no segundo: $`x=1`$ e $`y=1`$.

**Exemplo 6 (mmc no dia a dia).** Dois ônibus saem juntos às 6h. Um parte a cada 12 min e o outro, a cada 18 min. Quando saem juntos de novo?

$`\text{mmc}(12,18)=36`$. Às 6h36.

**Exemplo 7 (consecutivos).** Mostre que $`n`$ e $`n+1`$ são primos entre si.

$`(n+1)\cdot1+n\cdot(-1)=1`$. Pelo Teorema 2, o mdc é 1.

## 5. Erros comuns

- **Aceitar resto negativo.**
- **Dizer que $`ax+by=c`$ tem solução sempre.** Só quando $`\text{mdc}(a,b)\mid c`$.
- **Achar que $`x`$ e $`y`$ são únicos.** Se $`(x,y)`$ serve, $`(x+b,y-a)`$ também serve.
- **Concluir que $`ax+by=c`$ implica $`\text{mdc}=c`$.** Só implica que o mdc **divide** $`c`$. A exceção é $`c=1`$.
- **Trocar menores e maiores expoentes** no mdc e no mmc.

## 6. Resumo

- $`a=bq+r`$, com $`0\le r<b`$, de modo único.
- $`\text{mdc}(a,b)`$ é a menor combinação linear positiva de $`a`$ e $`b`$.
- $`\text{mdc}(a,b)=1`$ equivale a existir $`ax+by=1`$.
- $`\text{mdc}\cdot\text{mmc}=ab`$.

## Questões

**Nível 1: conceitos**

1. Ache quociente e resto: (a) 47 por 18; (b) $`-1`$ por 9; (c) 5 por 12.
2. Calcule, pela fatoração, mdc e mmc de 315 e 250.
3. Verdadeiro ou falso: (a) 9 e 16 são primos entre si; (b) se $`8x+12y=4`$ tem solução, então $`8x+12y=6`$ também tem; (c) $`\text{mdc}(a,a)=a`$ para $`a>0`$.

**Nível 2: aplicação**

4. O resto da divisão de $`n`$ por 12 é 7. Qual é o resto de $`5n`$ por 12? E o de $`n`$ por 4?
5. Dois números positivos têm mdc 6 e mmc 180. Um deles é 36. Qual é o outro?
6. Três luzes piscam a cada 4, 6 e 10 segundos. Piscaram juntas agora. Em quanto tempo piscam juntas de novo?
7. Quais valores inteiros positivos menores que 30 a expressão $`14x+21y`$ assume?

**Nível 3: demonstração**

8. Prove que o quadrado de um ímpar deixa resto 1 na divisão por 8.
9. Prove que, se $`\text{mdc}(a,b)=1`$ e $`\text{mdc}(a,c)=1`$, então $`\text{mdc}(a,bc)=1`$.
10. Prove que $`\text{mdc}(ta,tb)=t\cdot\text{mdc}(a,b)`$, para $`t>0`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) $`q=2`$, $`r=11`$. (b) $`q=-1`$, $`r=8`$. (c) $`q=0`$, $`r=5`$.
2. $`315=3^2\cdot5\cdot7`$ e $`250=2\cdot5^3`$. $`\text{mdc}=5`$ e $`\text{mmc}=2\cdot3^2\cdot5^3\cdot7=15\,750`$.
3. (a) Verdadeiro. (b) Falso: $`\text{mdc}(8,12)=4`$ divide 4, mas não 6. (c) Verdadeiro.
4. $`n=12k+7`$. $`5n=60k+35=12(5k+2)+11`$: resto 11. $`n=4(3k+1)+3`$: resto 3.
5. $`6\cdot180/36=30`$.
6. $`\text{mmc}(4,6,10)=60`$ segundos.
7. Os múltiplos de $`\text{mdc}(14,21)=7`$: 7, 14, 21 e 28.
8. $`(2k+1)^2=4k(k+1)+1`$. Um dos fatores $`k`$ e $`k+1`$ é par, então $`4k(k+1)`$ é múltiplo de 8.
9. $`ax+by=1`$ e $`az+cw=1`$. Multiplicando, $`1=a(axz+xcw+byz)+bc(yw)`$. Logo existe combinação linear de $`a`$ e $`bc`$ igual a 1.
10. $`\text{mdc}(ta,tb)`$ é a menor combinação positiva $`tax+tby=t(ax+by)`$. Como $`t>0`$, ela ocorre quando $`ax+by`$ é mínimo, igual a $`\text{mdc}(a,b)`$.

</details>

## No computador

[`aula11.py`](aula11.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 10](../aula-10-numeros-primos) | [Início](../README.md) | [Aula 12](../aula-12-algoritmo-euclides)
