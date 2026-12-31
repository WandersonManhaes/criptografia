# Aula 17 – Teorema de Fermat

**Conteúdo:** pequeno teorema de Fermat, potências módulo primo, redução de expoentes, inversas por potência e equações sem solução.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- enunciar e demonstrar o pequeno teorema de Fermat;
- calcular potências com expoentes enormes módulo um primo;
- achar inversas por meio de potências;
- usar congruências para mostrar que uma equação não tem solução inteira.

## 1. Uma regularidade

Potências módulo 7:

| $`a`$ | $`a^2`$ | $`a^3`$ | $`a^4`$ | $`a^5`$ | $`a^6`$ |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | **1** |
| 2 | 4 | 1 | 2 | 4 | **1** |
| 3 | 2 | 6 | 4 | 5 | **1** |
| 4 | 2 | 1 | 4 | 2 | **1** |
| 5 | 4 | 6 | 2 | 3 | **1** |
| 6 | 1 | 6 | 1 | 6 | **1** |

A coluna de $`a^6`$ é toda de 1. Com 11 no lugar de 7, isso acontece na coluna de $`a^{10}`$.

## 2. O teorema

### Teorema 1 (pequeno teorema de Fermat)

*Se $`p`$ é primo e $`p\nmid a`$, então*

```math
a^{p-1}\equiv1\pmod p .
```

**Demonstração.** Considere $`a,2a,3a,\dots,(p-1)a`$. Nenhum é múltiplo de $`p`$, pelo lema de Euclides. E são incongruentes entre si: se $`ia\equiv ja\pmod p`$, como $`\text{mdc}(a,p)=1`$, cancela-se $`a`$ e $`i\equiv j`$, logo $`i=j`$.

São, então, $`p-1`$ classes não nulas diferentes, ou seja, **todas** as classes não nulas, em outra ordem. Os produtos são iguais:

```math
a\cdot2a\cdot3a\cdots(p-1)a\equiv1\cdot2\cdot3\cdots(p-1)\pmod p,
```

isto é, $`a^{p-1}(p-1)!\equiv(p-1)!`$. Como $`p`$ não divide $`(p-1)!`$, podemos cancelá-lo. $`\blacksquare`$

![Multiplicar por 3 módulo 7 só troca a ordem](figura-1.png)

### Corolário 1

*Se $`p`$ é primo, então $`a^p\equiv a\pmod p`$ para todo inteiro $`a`$.*

**Demonstração.** Se $`p\nmid a`$, multiplique o teorema por $`a`$. Se $`p\mid a`$, os dois lados são 0. $`\blacksquare`$

Fermat enunciou o resultado em uma carta de 1640, sem demonstração. Euler publicou uma em 1736. Não confunda com o **último** teorema de Fermat, sobre $`x^n+y^n=z^n`$, provado por Wiles em 1995.

## 3. Consequências

### Reduzir o expoente

*Se $`p\nmid a`$ e $`k\equiv r\pmod{p-1}`$, com $`k,r\ge0`$, então $`a^k\equiv a^r\pmod p`$.*

De fato, se $`k=(p-1)q+r`$, então $`a^k=(a^{p-1})^qa^r\equiv a^r`$.

**O expoente se reduz módulo $`p-1`$, e a base, módulo $`p`$.** Essa diferença é a origem do RSA.

### Inversa por potência

De $`a\cdot a^{p-2}\equiv1`$, vem $`a^{-1}\equiv a^{p-2}\pmod p`$.

### A recíproca falha

Se $`a^{n-1}\not\equiv1\pmod n`$ para algum $`a`$ com $`n\nmid a`$, então $`n`$ é **composto**, com certeza. Mas $`a^{n-1}\equiv1`$ não garante que $`n`$ seja primo: $`2^{340}\equiv1\pmod{341}`$ e $`341=11\cdot31`$. O assunto da próxima aula é tirar proveito disso.

## 4. Equações sem solução

Se uma equação tem solução inteira, tem solução módulo **qualquer** $`n`$. Então basta achar um $`n`$ em que ela não tenha.

A arte está na escolha: módulo 4 ou 8 para quadrados; 7 ou 9 para cubos; 5 ou 16 para quartas potências. O teorema de Fermat orienta: módulo 7, $`(x^3)^2=x^6\equiv0`$ ou $`1`$, e então $`x^3\equiv0,1`$ ou $`6`$.

## 5. Exemplos resolvidos

**Exemplo 1 (direto).** Ache o resto de $`2^{100}`$ por 101.

101 é primo e não divide 2. O resto é 1.

**Exemplo 2 (reduzir).** Ache o resto de $`3^{1000}`$ por 17.

$`1000=16\cdot62+8`$. $`3^{1000}\equiv3^8`$. $`3^2=9`$, $`3^4=81\equiv13`$, $`3^8\equiv169\equiv16`$. O resto é 16.

**Exemplo 3 (base grande).** Ache o resto de $`100^{50}`$ por 13.

$`100\equiv9\pmod{13}`$ e $`50\equiv2\pmod{12}`$. $`9^2=81\equiv3`$.

**Exemplo 4 (inversa).** Ache a inversa de 5 módulo 13.

$`5^{11}`$. $`5^2=25\equiv-1`$; $`5^{10}\equiv(-1)^5=-1`$; $`5^{11}\equiv-5\equiv8`$. Conferindo: $`40=39+1`$.

**Exemplo 5 (torre).** Ache o resto de $`2^{3^{100}}`$ por 7.

O expoente se reduz módulo 6. $`3^{100}\equiv3\pmod6`$: é ímpar e múltiplo de 3. $`2^3=8\equiv1`$. O resto é 1.

**Exemplo 6 (equação).** Mostre que $`x^3+y^3=1\,000\,004`$ não tem solução inteira.

Tentemos o módulo 7. $`1\,000\,004\equiv5\pmod7`$, já que $`10^6\equiv1`$. Módulo 7, os cubos são 0, 1 e 6. As somas de dois são 0, 1, 2, 5 e 6. O 5 aparece: $`6+6=12\equiv5`$. O módulo 7 não decide. Módulo 9, os cubos são 0, 1 e 8, e as somas, 0, 1, 2, 7 e 8. E $`1\,000\,004\equiv5\pmod9`$. Não há solução.

**Exemplo 7 (raiz sétima).** Sabe-se que $`x^7\equiv5\pmod{11}`$. Ache $`x`$.

Procure $`d`$ com $`7d\equiv1\pmod{10}`$: $`d=3`$. Então $`x\equiv x^{21}=(x^7)^3\equiv125\equiv4`$. Conferindo: $`4^7=16384=11\cdot1489+5`$. É a decifragem do RSA, em miniatura.

## 6. Erros comuns

- **Aplicar com módulo composto.** $`2^{5}\equiv2\pmod6`$, e não 1.
- **Reduzir o expoente módulo $`p`$.** É módulo $`p-1`$.
- **Esquecer $`p\nmid a`$.** $`7^6\equiv0\pmod7`$.
- **Usar a recíproca** para afirmar que um número é primo.

## 7. Resumo

- $`p`$ primo e $`p\nmid a`$ dão $`a^{p-1}\equiv1\pmod p`$.
- Expoentes se reduzem módulo $`p-1`$.
- $`a^{-1}\equiv a^{p-2}\pmod p`$.
- Para provar que uma equação não tem solução inteira, basta um módulo em que ela falhe.

## Questões

**Nível 1: conceitos**

1. Calcule: (a) $`5^{12}\bmod13`$; (b) $`5^{13}\bmod13`$; (c) $`26^{12}\bmod13`$.
2. Ache a inversa de 3 módulo 11 por potência.
3. Explique por que $`2^{14}\bmod15=4`$ prova que 15 é composto.

**Nível 2: aplicação**

4. Ache os restos: (a) $`7^{222}`$ por 11; (b) $`2^{1000}`$ por 13; (c) $`3^{2026}`$ por 23.
5. Ache o resto de $`1^6+2^6+\cdots+6^6`$ por 7.
6. Resolva $`x^3\equiv2\pmod{11}`$.
7. Ache o resto de $`5^{7^{20}}`$ por 11.

**Nível 3: demonstração**

8. Mostre que $`x^2+y^2=8z+6`$ não tem solução inteira.
9. Prove que $`n^7-n`$ é múltiplo de 42 para todo inteiro $`n`$.
10. Seja $`p`$ um primo diferente de 2 e de 5. Prove que $`p`$ divide algum número da forma $`99\dots9`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) 1. (b) 5. (c) 0, pois $`13\mid26`$.
2. $`3^9`$: $`3^5=243\equiv1`$, e $`3^9\equiv3^4=81\equiv4`$. Conferindo: $`12\equiv1`$.
3. Se 15 fosse primo, como $`15\nmid2`$, o resto seria 1.
4. (a) $`222\equiv2\pmod{10}`$: $`49\equiv5`$. (b) $`1000\equiv4\pmod{12}`$: $`16\equiv3`$. (c) $`2026\equiv2\pmod{22}`$: 9.
5. Cada parcela é $`\equiv1`$: a soma é 6.
6. $`3d\equiv1\pmod{10}`$: $`d=7`$. $`x\equiv2^7=128\equiv7`$. Conferindo: $`343=341+2`$.
7. $`7^2\equiv-1`$ e $`7^4\equiv1\pmod{10}`$: $`7^{20}\equiv1`$. O resto é 5.
8. Módulo 8, os quadrados são 0, 1 e 4. As somas de dois são 0, 1, 2, 4 e 5. Nunca 6.
9. $`42=2\cdot3\cdot7`$. Pelo Corolário, $`n^7\equiv n\pmod7`$. Módulo 2, $`n^7\equiv n`$. Módulo 3, $`n^3\equiv n`$ dá $`n^7=(n^3)^2n\equiv n^3\equiv n`$. Como 2, 3 e 7 são primos entre si dois a dois, 42 divide (Aula 12, Questão 9).
10. $`p\nmid10`$, então $`10^{p-1}\equiv1\pmod p`$. Logo $`p\mid10^{p-1}-1`$, que tem $`p-1`$ noves.

</details>

## No computador

[`aula17.py`](aula17.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 16](../aula-16-divisao-modular) | [Início](../README.md) | [Aula 18](../aula-18-testes-primalidade)
