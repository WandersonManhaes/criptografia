# Aula 19 – Teorema de Euler

**Conteúdo:** função φ de Euler, fórmula pela fatoração, teorema de Euler, redução de expoentes com módulo composto e a ponte para o RSA.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- calcular $`\varphi(n)`$ pela definição e pela fatoração;
- demonstrar o teorema de Euler;
- reduzir expoentes com módulo composto;
- explicar por que $`\varphi(n)`$ é fácil para quem conhece os fatores de $`n`$ e difícil para os outros.

## 1. A função φ

### Definição

$`\varphi(n)`$ é a quantidade de inteiros entre 1 e $`n`$ que são primos com $`n`$.

Para $`n=12`$: 1, 5, 7 e 11. Então $`\varphi(12)=4`$. Pela Aula 16, $`\varphi(n)`$ é o número de elementos de $`\mathbb Z_n^{\ast}`$, as classes com inversa.

Se $`p`$ é primo, $`\varphi(p)=p-1`$.

### Proposição 1

*Se $`p`$ é primo e $`k\ge1`$, então $`\varphi(p^k)=p^k-p^{k-1}`$.*

**Demonstração.** Os inteiros entre 1 e $`p^k`$ que **não** são primos com $`p^k`$ são os múltiplos de $`p`$: $`p,2p,\dots,p^{k-1}\cdot p`$. São $`p^{k-1}`$. $`\blacksquare`$

### Proposição 2

*Se $`\text{mdc}(m,n)=1`$, então $`\varphi(mn)=\varphi(m)\varphi(n)`$.*

**Demonstração.** Disponha 1, 2, ..., $`mn`$ em $`n`$ linhas de $`m`$ números:

```math
\begin{matrix}
1&2&\cdots&m\\
m+1&m+2&\cdots&2m\\
\vdots&&&\vdots\\
(n-1)m+1&\cdots&&nm
\end{matrix}
```

Um número é primo com $`mn`$ quando é primo com $`m`$ e com $`n`$. Na coluna $`r`$, todos são congruentes a $`r`$ módulo $`m`$. Então são todos primos com $`m`$ ou nenhum é. São $`\varphi(m)`$ colunas que servem.

Em cada uma, os $`n`$ números $`r,\,m+r,\dots,(n-1)m+r`$ são incongruentes módulo $`n`$, porque $`m`$ pode ser cancelado. Logo percorrem todos os restos módulo $`n`$, e exatamente $`\varphi(n)`$ são primos com $`n`$. O total é $`\varphi(m)\varphi(n)`$. $`\blacksquare`$

![Contagem para m = 8 e n = 9](figura-1.png)

### Fórmula geral

*Se $`n=p_1^{e_1}\cdots p_k^{e_k}`$, então*

```math
\varphi(n)=n\left(1-\frac1{p_1}\right)\cdots\left(1-\frac1{p_k}\right).
```

Só importam os primos que aparecem, e não os expoentes. Para $`n=360`$, com primos 2, 3 e 5: $`360\cdot\frac12\cdot\frac23\cdot\frac45=96`$.

**O caso do RSA.** Se $`n=pq`$, com $`p`$ e $`q`$ primos distintos, $`\varphi(n)=(p-1)(q-1)`$.

## 2. O teorema de Euler

### Teorema 1

*Se $`\text{mdc}(a,n)=1`$, então $`a^{\varphi(n)}\equiv1\pmod n`$.*

**Demonstração.** Sejam $`r_1,\dots,r_t`$, com $`t=\varphi(n)`$, os inteiros entre 1 e $`n`$ primos com $`n`$. Os números $`ar_1,\dots,ar_t`$ também são primos com $`n`$ e são incongruentes, pois $`a`$ se cancela. São, então, as mesmas classes em outra ordem. Multiplicando:

```math
a^t\,r_1r_2\cdots r_t\equiv r_1r_2\cdots r_t\pmod n .
```

O produto $`r_1\cdots r_t`$ é primo com $`n`$ e pode ser cancelado. $`\blacksquare`$

É a mesma demonstração do teorema de Fermat (Aula 17), que é o caso $`n=p`$.

### Consequências

- **Expoentes se reduzem** módulo $`\varphi(n)`$, se $`\text{mdc}(a,n)=1`$.
- **Inversa:** $`a^{-1}\equiv a^{\varphi(n)-1}\pmod n`$.

**Cuidado.** $`\varphi(n)`$ nem sempre é o **menor** expoente que dá 1. Módulo 8, $`\varphi(8)=4`$, mas $`a^2\equiv1`$ para todo $`a`$ ímpar.

## 3. A ponte para o RSA

Se $`n=pq`$ tem 600 algarismos, quem conhece $`p`$ e $`q`$ calcula $`\varphi(n)`$ com uma multiplicação. Quem só conhece $`n`$ não tem método prático. E saber $`\varphi(n)`$ é o mesmo que saber fatorar:

*Se $`n=pq`$ e $`\varphi(n)`$ são conhecidos, então $`p+q=n-\varphi(n)+1`$, e $`p`$ e $`q`$ são as raízes de $`x^2-(p+q)x+n=0`$.*

De fato, $`\varphi(n)=pq-(p+q)+1`$.

## 4. Exemplos resolvidos

**Exemplo 1 (definição).** Calcule $`\varphi(9)`$ listando.

1, 2, 4, 5, 7 e 8: $`\varphi(9)=6`$. Pela Proposição 1, $`9-3=6`$.

**Exemplo 2 (fatoração).** Calcule $`\varphi(72)`$, $`\varphi(100)`$ e $`\varphi(1001)`$.

$`\varphi(8)\varphi(9)=4\cdot6=24`$. $`\varphi(4)\varphi(25)=2\cdot20=40`$. $`6\cdot10\cdot12=720`$.

**Exemplo 3 (dois últimos algarismos).** Ache os dois últimos algarismos de $`3^{1000}`$.

$`\varphi(100)=40`$ e $`\text{mdc}(3,100)=1`$. $`1000=40\cdot25`$. Então $`3^{1000}\equiv1`$: 01.

**Exemplo 4 (reduzir).** Ache o resto de $`7^{83}`$ por 30.

$`\varphi(30)=1\cdot2\cdot4=8`$. $`83\equiv3`$. $`7^3=343\equiv13`$.

**Exemplo 5 (inversa).** Ache a inversa de 7 módulo 20.

$`\varphi(20)=8`$. $`7^2=49\equiv9`$, $`7^4\equiv81\equiv1`$. $`7^7=7^4\cdot7^2\cdot7\equiv63\equiv3`$. Conferindo: $`21\equiv1`$.

**Exemplo 6 (não se aplica).** $`\varphi(12)=4`$. Vale $`2^4\equiv1\pmod{12}`$?

Não: $`16\equiv4`$. $`\text{mdc}(2,12)=2`$, e nenhuma potência de 2 é $`\equiv1`$.

**Exemplo 7 (fatorar com φ).** $`n=2623`$ é produto de dois primos e $`\varphi(n)=2520`$. Ache-os.

$`p+q=2623-2520+1=104`$. $`x^2-104x+2623=0`$, com $`\Delta=10816-10492=324=18^2`$. $`x=\frac{104\pm18}2`$: 61 e 43.

## 5. Erros comuns

- **$`\varphi(p^2)=(p-1)^2`$.** É $`p^2-p`$. A regra do produto exige fatores primos entre si.
- **$`\varphi(n)=n-1`$ para $`n`$ composto.** Só vale para primos.
- **Usar Euler com $`\text{mdc}(a,n)>1`$.**
- **Reduzir a base módulo $`\varphi(n)`$, ou o expoente módulo $`n`$.** É o contrário.

## 6. Resumo

- $`\varphi(n)=n\prod\left(1-\frac1p\right)`$, e $`\varphi(pq)=(p-1)(q-1)`$.
- $`\text{mdc}(a,n)=1`$ dá $`a^{\varphi(n)}\equiv1\pmod n`$.
- Para $`n=pq`$, conhecer $`\varphi(n)`$ equivale a conhecer os fatores.

## Questões

**Nível 1: conceitos**

1. Calcule $`\varphi(90)`$, $`\varphi(250)`$ e $`\varphi(1620)`$.
2. Quantas frações irredutíveis $`\frac k{36}`$ há entre 0 e 1?
3. Verifique o teorema de Euler para $`a=5`$ e $`n=12`$.

**Nível 2: aplicação**

4. Ache os restos: (a) $`3^{203}`$ por 50; (b) $`7^{2026}`$ por 100.
5. Quantas horas do relógio de 12 horas você visita andando de 5 em 5, a partir das 12? E de 3 em 3? Que relação há com o mdc?
6. $`n=11\,413`$ é produto de dois primos e $`\varphi(n)=11\,200`$. Ache-os.
7. Ache todos os $`n`$ com $`\varphi(n)=2`$.

**Nível 3: demonstração**

8. Prove que $`\varphi(n)`$ é par para todo $`n>2`$.
9. Prove que a soma dos inteiros entre 1 e $`n`$ primos com $`n`$ é $`\frac{n\varphi(n)}2`$, para $`n>1`$.
10. Prove que $`\sum_{d\mid n}\varphi(d)=n`$. (Simplifique as frações $`\frac1n,\frac2n,\dots,\frac nn`$.)

<details>
<summary><b>Gabarito comentado</b></summary>

1. $`24`$; $`\varphi(2)\varphi(125)=100`$; $`1620=2^2\cdot3^4\cdot5`$: $`2\cdot54\cdot4=432`$.
2. $`\varphi(36)=12`$.
3. $`\varphi(12)=4`$. $`5^2=25\equiv1`$, então $`5^4\equiv1`$.
4. (a) $`\varphi(50)=20`$, $`203\equiv3`$: 27. (b) $`\varphi(100)=40`$, $`2026\equiv26`$. Melhor: $`7^4=2401\equiv1`$ e $`2026\equiv2\pmod4`$: 49.
5. De 5 em 5, todas as 12. De 3 em 3, 4. O número de horas é $`\frac{12}{\text{mdc}(k,12)}`$. Visitam-se todas quando $`k`$ é primo com 12, e há $`\varphi(12)=4`$ passos assim.
6. $`p+q=214`$. $`\Delta=214^2-4\cdot11413=45796-45652=144`$. $`p,q=\frac{214\pm12}2`$: 113 e 101.
7. 3, 4 e 6. Se um primo $`p`$ divide $`n`$, $`p-1`$ divide $`\varphi(n)=2`$, logo $`p\le3`$. Com $`n=2^i3^j`$, $`j\ge2`$ daria fator 3, e $`i\ge3`$ daria fator 4. Testam-se 2, 3, 4, 6 e 12.
8. Se $`\text{mdc}(k,n)=1`$, então $`\text{mdc}(n-k,n)=1`$. Os números se emparelham em $`\lbrace k,n-k\rbrace`$. Só haveria par com elementos iguais se $`k=\frac n2`$, e $`\text{mdc}\left(\frac n2,n\right)=\frac n2>1`$ para $`n>2`$ par.
9. Para $`n>2`$, cada par da Questão 8 soma $`n`$, e há $`\frac{\varphi(n)}2`$ pares. Para $`n=2`$, a soma é $`1=\frac{2\cdot1}2`$.
10. São $`n`$ frações. Na forma irredutível, cada uma tem como denominador um divisor $`d`$ de $`n`$, e as de denominador $`d`$ são $`\frac kd`$, com $`1\le k\le d`$ e $`\text{mdc}(k,d)=1`$. São $`\varphi(d)`$. Somando, $`n`$.

</details>

## No computador

[`aula19.py`](aula19.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 18](../aula-18-testes-primalidade) | [Início](../README.md) | [Aula 20](../aula-20-teorema-chines)
