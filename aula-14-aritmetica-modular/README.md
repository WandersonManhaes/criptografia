# Aula 14 – Aritmética modular: congruências

**Conteúdo:** congruência módulo n, propriedades, aritmética do relógio, critérios de divisibilidade, dígitos verificadores e potências modulares.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- usar a notação $`a\equiv b\pmod n`$ e suas propriedades;
- escrever as cifras de César e de Vigenère como contas módulo 26;
- demonstrar critérios de divisibilidade;
- calcular $`a^k\bmod n`$ com poucas multiplicações.

## 1. Congruência

### Definição

Seja $`n`$ um inteiro positivo. Dizemos que $`a`$ é **congruente** a $`b`$ **módulo** $`n`$, e escrevemos

```math
a\equiv b\pmod n,
```

se $`n\mid(a-b)`$.

Exemplos: $`17\equiv5\pmod{12}`$, pois $`12\mid12`$. $`-1\equiv25\pmod{26}`$, pois $`26\mid-26`$. A notação é de Gauss (1801).

### Proposição 1

*$`a\equiv b\pmod n`$ se, e somente se, $`a`$ e $`b`$ deixam o mesmo resto na divisão por $`n`$.*

**Demonstração.** Sejam $`a=nq+r`$ e $`b=nq'+r'`$, com $`0\le r,r'<n`$. Então $`a-b=n(q-q')+(r-r')`$. Assim, $`n\mid(a-b)`$ equivale a $`n\mid(r-r')`$. Como $`-n<r-r'<n`$, isso equivale a $`r=r'`$. $`\blacksquare`$

**O relógio.** Às 9 horas, somam-se 5 horas e o ponteiro marca 2: $`9+5=14\equiv2\pmod{12}`$. Todo dia você faz contas módulo 12.

**Dois usos de "mod".** $`a\bmod n`$ é um **número**, o resto. $`a\equiv b\pmod n`$ é uma **relação** entre dois números.

## 2. Propriedades

### Proposição 2

*Se $`a\equiv b\pmod n`$ e $`c\equiv d\pmod n`$, então*

1. $`a+c\equiv b+d\pmod n`$;
2. $`ac\equiv bd\pmod n`$;
3. $`a^k\equiv b^k\pmod n`$, *para todo inteiro* $`k\ge1`$.

**Demonstração.** (1) $`(a+c)-(b+d)=(a-b)+(c-d)`$, soma de múltiplos de $`n`$. (2) $`ac-bd=c(a-b)+b(c-d)`$, também múltiplo de $`n`$. (3) Aplique (2) repetidas vezes. $`\blacksquare`$

**Consequência prática.** Em somas e produtos, pode-se trocar um número pelo resto **a qualquer momento**. Os números nunca crescem.

**O que não vale: cancelar.** $`2\cdot4\equiv2\cdot1\pmod 6`$, mas $`4\not\equiv1\pmod 6`$. A Aula 16 diz quando se pode cancelar.

## 3. As cifras em linguagem modular

Com $`A=0,B=1,\dots,Z=25`$:

| Cifra | Cifrar | Decifrar |
|---|---|---|
| César | $`c\equiv m+k`$ | $`m\equiv c-k`$ |
| Vigenère | $`c_i\equiv m_i+k_i`$ | $`m_i\equiv c_i-k_i`$ |

todas módulo 26. A chave de Vigenère repete-se com período $`t`$: $`k_{i+t}=k_i`$.

![Somar 5 módulo 26 é girar o círculo](figura-1.png)

## 4. Critérios de divisibilidade

Escreva $`N=a_k10^k+\cdots+a_1\cdot10+a_0`$.

- **Por 9 e por 3.** $`10\equiv1`$, então $`10^i\equiv1`$ e $`N\equiv a_k+\cdots+a_0`$. O número e a soma dos algarismos deixam o mesmo resto.
- **Por 11.** $`10\equiv-1\pmod{11}`$, então $`N\equiv a_0-a_1+a_2-a_3+\cdots`$.
- **Por 4.** $`100\equiv0`$: bastam os dois últimos algarismos. **Por 8**, os três últimos.

## 5. Potências rápidas

Para achar $`a^k\bmod n`$ com $`k`$ grande, usam-se **quadrados sucessivos**.

**Um caso.** Calcule $`3^{45}\bmod100`$.

```math
\begin{aligned}
3^2&\equiv9,\quad3^4\equiv81,\quad3^8\equiv81^2=6561\equiv61,\\
3^{16}&\equiv61^2=3721\equiv21,\quad3^{32}\equiv21^2=441\equiv41 .
\end{aligned}
```

Em binário, $`45=32+8+4+1`$. Então $`3^{45}\equiv41\cdot61\cdot81\cdot3`$. Reduzindo a cada passo: $`41\cdot61=2501\equiv1`$; $`1\cdot81=81`$; $`81\cdot3=243\equiv43`$. Os dois últimos algarismos de $`3^{45}`$ são 43.

**Custo.** Se $`k`$ tem $`b`$ bits, são no máximo $`2b`$ multiplicações. Para um expoente de 2048 bits, cerca de 4 mil. O caminho direto exigiria $`2^{2048}`$. O RSA só é viável por causa disso.

Em Python, `pow(a, k, n)` faz essa conta.

## 6. Exemplos resolvidos

**Exemplo 1 (verificar).** Mostre que $`5+7t\equiv5\pmod7`$ para todo inteiro $`t`$.

A diferença $`(5+7t)-5=7t`$ é múltipla de 7.

**Exemplo 2 (dia da semana).** Hoje é quinta-feira. Que dia será daqui a 100 dias?

$`100=7\cdot14+2\equiv2\pmod7`$. Sábado.

**Exemplo 3 (César).** Decifre a letra $`B`$ com $`k=5`$.

$`1-5=-4\equiv22\pmod{26}`$: $`W`$.

**Exemplo 4 (critério de 9).** Qual é o resto de 987 654 321 por 9? E por 11?

A soma dos algarismos é 45: resto 0. Por 11, $`1-2+3-4+5-6+7-8+9=5`$: resto 5.

**Exemplo 5 (potência).** Ache o resto de $`2^{303}`$ por 15.

$`2^4=16\equiv1`$. $`303=4\cdot75+3`$. $`2^{303}\equiv1^{75}\cdot2^3=8`$.

**Exemplo 6 (dígito verificador).** No código de barras EAN-13, com algarismos $`x_1,\dots,x_{13}`$, exige-se $`x_1+3x_2+x_3+3x_4+\cdots+x_{13}\equiv0\pmod{10}`$. Ache o último algarismo de um código que começa com 789012345678.

Soma: $`(7+9+1+3+5+7)+3(8+0+2+4+6+8)=32+84=116\equiv6`$. O último algarismo é $`10-6=4`$.

**Exemplo 7 (erro detectado).** Por que esse código detecta a troca de um único algarismo?

Se $`x_i`$ vira $`x_i+e`$, com $`1\le|e|\le9`$, a soma muda de $`e`$ ou $`3e`$. Nenhum dos dois é múltiplo de 10, pois $`\text{mdc}(3,10)=1`$. A congruência falha.

## 7. Erros comuns

- **Cancelar fatores** sem verificar o mdc.
- **Reduzir o expoente módulo $`n`$.** $`2^{5}\not\equiv2^{0}\pmod5`$: $`32\equiv2`$. A redução do expoente segue outra regra (Aulas 17 e 19).
- **Resto negativo:** $`-4\bmod26`$ é 22.
- **Calcular a potência inteira para depois reduzir.**

## 8. Resumo

- $`a\equiv b\pmod n`$ quando $`n\mid(a-b)`$, ou seja, mesmo resto.
- Somas, produtos e potências respeitam a congruência. A divisão, nem sempre.
- Quadrados sucessivos calculam $`a^k\bmod n`$ em cerca de $`2\log_2k`$ passos.

## Questões

**Nível 1: conceitos**

1. Verdadeiro ou falso: (a) $`25\equiv1\pmod{12}`$; (b) $`-5\equiv14\pmod3`$; (c) $`12\equiv2\pmod3`$; (d) $`-7\equiv3\pmod{10}`$.
2. Calcule: (a) $`(47+38)\bmod10`$; (b) $`(47\cdot38)\bmod10`$; (c) $`-31\bmod26`$.
3. São 22h. Que horas serão daqui a 1000 horas?

**Nível 2: aplicação**

4. Ache o resto de $`7^{250}`$ por 48.
5. Calcule $`5^{37}\bmod 23`$ com quadrados sucessivos.
6. Ache o algarismo das unidades de $`7^{2026}`$.
7. O número $`73\square4`$ é múltiplo de 11. Qual é o algarismo que falta?

**Nível 3: demonstração**

8. Prove que nenhum quadrado perfeito termina em 2, 3, 7 ou 8.
9. Prove que, se $`a\equiv b\pmod n`$ e $`d\mid n`$, com $`d>0`$, então $`a\equiv b\pmod d`$.
10. Prove que $`3^{2n+1}+2^{n+2}`$ é múltiplo de 7 para todo $`n\ge0`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Verdadeiro: 24. (b) Falso: $`-19`$ não é múltiplo de 3. (c) Falso. (d) Verdadeiro: $`-10`$.
2. (a) 5. (b) $`7\cdot8=56`$: 6. (c) $`-31+52=21`$.
3. $`1000=24\cdot41+16`$. $`22+16=38\equiv14`$: 14h.
4. $`7^2=49\equiv1`$. $`7^{250}=(7^2)^{125}\equiv1`$.
5. $`5^2\equiv2`$, $`5^4\equiv4`$, $`5^8\equiv16`$, $`5^{16}\equiv256\equiv3`$, $`5^{32}\equiv9`$. $`37=32+4+1`$: $`9\cdot4\cdot5=180\equiv19`$.
6. $`7^2\equiv-1`$ e $`7^4\equiv1\pmod{10}`$. $`2026=4\cdot506+2`$: $`7^2=49`$. Unidades: 9.
7. $`4-x+3-7=-x\equiv0\pmod{11}`$: $`x=0`$. De fato, $`7304=11\cdot664`$.
8. O último algarismo de $`n^2`$ é $`n^2\bmod10`$, que só depende de $`n\bmod10`$. Os quadrados de 0 a 9 terminam em 0, 1, 4, 9, 6, 5, 6, 9, 4 e 1.
9. $`d\mid n`$ e $`n\mid(a-b)`$ dão $`d\mid(a-b)`$, pela transitividade.
10. $`3^{2n+1}=3\cdot9^n\equiv3\cdot2^n`$ e $`2^{n+2}=4\cdot2^n`$. A soma é $`\equiv7\cdot2^n\equiv0\pmod7`$.

</details>

## No computador

[`aula14.py`](aula14.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 13](../aula-13-crivo-primos) | [Início](../README.md) | [Aula 15](../aula-15-classes-congruencia)
