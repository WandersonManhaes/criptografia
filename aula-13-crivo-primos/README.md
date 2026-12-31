# Aula 13 – Crivo de Eratóstenes e distribuição dos primos

**Conteúdo:** teste por divisões sucessivas, crivo de Eratóstenes, função de contagem dos primos, teorema dos números primos e densidade de primos grandes.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- decidir se um inteiro pequeno é primo com o menor número de divisões;
- construir a tabela de primos com o crivo de Eratóstenes;
- estimar quantos primos há até um número dado;
- calcular a chance de um número grande sorteado ser primo.

**Por que isso importa.** Para criar uma chave RSA, sorteiam-se números enormes até encontrar primos. Duas perguntas aparecem: eles são frequentes o bastante? Como reconhecê-los? A primeira é respondida aqui. A segunda, na Aula 18.

## 1. Divisões sucessivas

### Proposição 1

*Se $`n>1`$ é composto, então $`n`$ tem um divisor primo $`p\le\sqrt n`$.*

**Demonstração.** $`n=ab`$, com $`1<a\le b<n`$. Se fosse $`a>\sqrt n`$, então $`ab>n`$. Logo $`a\le\sqrt n`$. Um divisor primo de $`a`$ divide $`n`$ e não passa de $`\sqrt n`$. $`\blacksquare`$

**Teste.** Divida $`n`$ pelos primos até $`\sqrt n`$. Se nenhum dividir, $`n`$ é primo.

**Limite.** O teste exige até cerca de $`\sqrt n`$ divisões. Para um número de 300 algarismos, $`\sqrt n\approx10^{150}`$. Não há computador que faça isso.

## 2. O crivo de Eratóstenes

Para listar **todos** os primos até $`N`$ (Eratóstenes, século III a.C.):

1. escreva os números de 2 a $`N`$;
2. tome o primeiro não riscado, $`p`$. Ele é primo;
3. risque os múltiplos de $`p`$, a partir de $`p^2`$;
4. repita até que $`p^2>N`$. Os que sobraram são primos.

Pode-se começar em $`p^2`$ porque os múltiplos menores, $`2p,3p,\dots,(p-1)p`$, têm um fator primo menor que $`p`$ e já foram riscados.

![Crivo de Eratóstenes até 120](figura-1.png)

Até 120, basta riscar os múltiplos de 2, 3, 5 e 7, pois $`11^2=121>120`$.

## 3. Quantos primos há até $`x`$?

Seja $`\pi(x)`$ a quantidade de primos menores ou iguais a $`x`$. (O símbolo não tem relação com o número 3,14...)

| $`x`$ | $`\pi(x)`$ | $`\frac{x}{\ln x}`$ | razão |
|---|---|---|---|
| $`10^2`$ | 25 | 21,7 | 1,151 |
| $`10^3`$ | 168 | 144,8 | 1,161 |
| $`10^4`$ | 1 229 | 1 085,7 | 1,132 |
| $`10^5`$ | 9 592 | 8 685,9 | 1,104 |
| $`10^6`$ | 78 498 | 72 382,4 | 1,084 |

### Teorema dos números primos

```math
\lim_{x\to\infty}\frac{\pi(x)}{x/\ln x}=1 .
```

Gauss e Legendre o conjecturaram por volta de 1800, a partir de tabelas. Hadamard e de la Vallée Poussin o demonstraram, separadamente, em 1896. A demonstração está fora do alcance deste curso.

**Leitura.** Perto de $`x`$, a proporção de primos é de cerca de $`\frac1{\ln x}`$. Os primos rareiam, mas devagar: ao dobrar o número de algarismos, a proporção só cai pela metade.

## 4. Primos para o RSA

Um número sorteado com 1024 bits é próximo de $`2^{1024}`$, e

```math
\ln\left(2^{1024}\right)=1024\ln2\approx710 .
```

Cerca de 1 em 710 é primo. Sorteando só **ímpares**, 1 em 355. Encontrar um primo leva poucas centenas de tentativas.

E não há risco de esgotar: só com 1024 bits há mais de $`10^{305}`$ primos.

## 5. Problemas em aberto

Perguntas simples sobre primos continuam sem resposta:

- **primos gêmeos:** há infinitos pares como 11 e 13?
- **Goldbach (1742):** todo par maior que 2 é soma de dois primos?

As duas foram verificadas até números muito grandes. Verificação não é demonstração.

## 6. Exemplos resolvidos

**Exemplo 1 (teste).** 211 é primo?

$`\sqrt{211}<15`$. Testam-se 2, 3, 5, 7, 11 e 13. Os restos são 1, 1, 1, 1, 2 e 3. É primo.

**Exemplo 2 (composto).** E 221?

$`\sqrt{221}<15`$. $`221=13\cdot17`$. É composto. O fator só aparece no último teste.

**Exemplo 3 (quantas divisões).** Quantos primos é preciso testar para decidir se 9 973 é primo?

$`\sqrt{9973}\approx99{,}9`$. São os 25 primos até 97.

**Exemplo 4 (estimativa).** Estime $`\pi(10^9)`$.

$`\frac{10^9}{\ln10^9}=\frac{10^9}{20{,}723}\approx4{,}83\cdot10^7`$. O valor exato é 50 847 534, e o erro é de cerca de 5%.

**Exemplo 5 (sorteio).** Sorteia-se um inteiro perto de $`10^{12}`$. Qual é a chance aproximada de ser primo? E se o último algarismo for 1, 3, 7 ou 9?

$`\frac1{12\ln10}\approx\frac1{27{,}6}\approx3{,}6\%`$. A restrição deixa 4 de cada 10 números e não perde primos: a chance se multiplica por $`2{,}5`$ e vai a cerca de 9%.

**Exemplo 6 (deserto).** Entre 114 e 126 não há primos. Verifique com o crivo.

O crivo até 126 precisa de 2, 3, 5, 7 e 11 ($`11^2=121\le126`$). Todos caem. O último, 121, é $`11^2`$.

**Exemplo 7 (tempo).** Um computador faz $`10^9`$ divisões por segundo. Quanto tempo leva, no pior caso, para testar por divisões um número de 40 algarismos?

$`\sqrt{10^{40}}=10^{20}`$ divisões, ou $`10^{11}`$ s: mais de 3 mil anos. Mesmo só com os primos até $`10^{20}`$, seriam cerca de 69 anos.

## 7. Erros comuns

- **Testar divisores até $`n`$ ou $`\frac n2`$.** Basta até $`\sqrt n`$.
- **Parar antes de $`\sqrt n`$.** $`221`$ engana quem para em 11.
- **Achar que números que "parecem primos" são primos.** $`91=7\cdot13`$, $`119=7\cdot17`$ e $`133=7\cdot19`$.
- **Usar $`\frac x{\ln x}`$ como valor exato.**
- **Usar logaritmo de base 10 no lugar do natural.**

## 8. Resumo

- Composto tem fator primo até $`\sqrt n`$.
- O crivo lista todos os primos até $`N`$. As divisões testam um número.
- $`\pi(x)\approx\frac x{\ln x}`$, e a proporção perto de $`x`$ é $`\frac1{\ln x}`$.
- Primos de 1024 bits são comuns o bastante para serem achados por sorteio.

## Questões

**Nível 1: conceitos**

1. Decida quais são primos: 229, 481, 1223.
2. Liste os primos entre 100 e 130.
3. No crivo até 1000, qual é o último primo cujos múltiplos precisam ser riscados?

**Nível 2: aplicação**

4. Estime $`\pi(200)`$ e compare com o valor exato, 46.
5. Quantos ímpares de 2048 bits é preciso testar, em média, até achar um primo?
6. Ache o menor $`n`$ tal que $`n^2+n+41`$ é composto.
7. Escreva 100 como soma de dois primos de todas as maneiras possíveis (sem contar a ordem).

**Nível 3: demonstração**

8. Prove que, no crivo, todo múltiplo composto $`m<p^2`$ de $`p`$ já foi riscado antes de se chegar a $`p`$.
9. Prove que há infinitos primos da forma $`4k+3`$. (Considere $`N=4p_1\cdots p_k-1`$.)
10. Prove que nenhum polinômio $`f(n)=n^2+bn+c`$, com $`b`$ e $`c`$ inteiros e $`c>1`$, dá primos para todo inteiro $`n\ge0`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. 229 é primo (testes até 13). $`481=13\cdot37`$. 1223 é primo (testes até 31).
2. 101, 103, 107, 109, 113 e 127.
3. 31, pois $`31^2=961\le1000`$ e $`37^2=1369>1000`$.
4. $`\frac{200}{\ln200}\approx37{,}7`$. O erro é de cerca de 18%.
5. $`2048\ln2\approx1419{,}6`$. Entre os ímpares, cerca de 710.
6. $`n=40`$: $`40^2+40+41=40\cdot41+41=41^2=1681`$. Para $`n`$ de 0 a 39, dá primo.
7. $`3+97`$, $`11+89`$, $`17+83`$, $`29+71`$, $`41+59`$ e $`47+53`$: seis maneiras.
8. $`m=pk`$ com $`1<k<p`$. Então $`k`$ tem um divisor primo $`q\le k<p`$. O primo $`q`$ foi tratado antes, e $`m`$ é múltiplo de $`q`$, maior ou igual a $`q^2`$, pois $`m=pk>q\cdot q`$.
9. Suponha que só haja $`p_1,\dots,p_k`$. O número $`N=4p_1\cdots p_k-1`$ é ímpar e da forma $`4j+3`$. Produto de números $`4j+1`$ é $`4j+1`$, então $`N`$ tem algum fator primo da forma $`4j+3`$, digamos $`p_i`$. Mas $`p_i`$ divide $`N+1`$, logo divide 1. Contradição.
10. $`f(c)=c^2+bc+c=c(c+b+1)`$ e $`f(2c)=c(4c+2b+1)`$ são múltiplos de $`c`$, assim como $`f(kc)`$ para todo $`k\ge0`$. Como $`f(kc)`$ cresce sem limite, algum desses valores é maior que $`c`$ e múltiplo de $`c>1`$. É composto.

</details>

## No computador

[`aula13.py`](aula13.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 12](../aula-12-algoritmo-euclides) | [Início](../README.md) | [Aula 14](../aula-14-aritmetica-modular)
