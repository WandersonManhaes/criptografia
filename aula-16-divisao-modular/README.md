# Aula 16 – Divisão modular

**Conteúdo:** inversa módulo n, congruências lineares, cancelamento, cálculo da inversa pelo algoritmo estendido e cifra afim.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- decidir quando $`a`$ tem inversa módulo $`n`$ e calculá-la;
- resolver $`ax\equiv b\pmod n`$ em todos os casos;
- cancelar fatores em congruências de modo correto;
- justificar por que a cifra afim exige $`\text{mdc}(a,26)=1`$.

## 1. Inversa módulo $`n`$

### Definição

$`b`$ é uma **inversa** de $`a`$ módulo $`n`$ se $`ab\equiv1\pmod n`$. Escrevemos $`b\equiv a^{-1}\pmod n`$.

"Dividir por $`a`$" passa a ser "multiplicar por $`a^{-1}`$". Módulo 7, $`3^{-1}=5`$, pois $`15\equiv1`$. Não há frações.

### Teorema 1

*$`a`$ tem inversa módulo $`n`$ se, e somente se, $`\text{mdc}(a,n)=1`$. Nesse caso, a inversa é única módulo $`n`$.*

**Demonstração.** $`ab\equiv1\pmod n`$ significa $`ab-1=nk`$, ou $`ab+n(-k)=1`$. Existem inteiros assim se, e somente se, $`\text{mdc}(a,n)=1`$ (Aula 11).

*Unicidade.* Se $`ab\equiv1`$ e $`ac\equiv1`$, então $`b\equiv b(ac)=(ab)c\equiv c`$. $`\blacksquare`$

O conjunto das classes com inversa é denotado por $`\mathbb Z_n^{\ast}`$. Por exemplo, $`\mathbb Z_{12}^{\ast}=\lbrace1,5,7,11\rbrace`$: as linhas completas da tabela da Aula 15. Se $`p`$ é primo, toda classe não nula tem inversa.

### Como calcular

Pelo **algoritmo estendido** (Aula 12): se $`ax+ny=1`$, então $`ax\equiv1\pmod n`$, e $`x`$ é a inversa.

**Um caso.** Inversa de 23 módulo 41:

| resto | $`q`$ | coeficiente de 23 |
|---|---|---|
| 41 | | 0 |
| 23 | | 1 |
| 18 | 1 | −1 |
| 5 | 1 | 2 |
| 3 | 3 | −7 |
| 2 | 1 | 9 |
| 1 | 1 | −16 |

$`23\cdot(-16)\equiv1`$. A inversa é $`-16\equiv25\pmod{41}`$. Conferindo: $`23\cdot25=575=41\cdot14+1`$.

A coluna do 41 não é necessária: módulo 41, ela some.

Em Python, `pow(23, -1, 41)`.

## 2. Congruências lineares

### Teorema 2

*Seja $`d=\text{mdc}(a,n)`$. A congruência $`ax\equiv b\pmod n`$ tem solução se, e somente se, $`d\mid b`$. Nesse caso, há exatamente $`d`$ soluções módulo $`n`$.*

**Demonstração.** A congruência equivale a $`ax-ny=b`$ para algum $`y`$, que tem solução se, e só se, $`d\mid b`$. Se $`x_0`$ é uma solução, todas são $`x_0+\frac nd t`$ (Aula 12). Dois valores $`t`$ e $`t'`$ dão a mesma classe módulo $`n`$ quando $`n\mid\frac nd(t-t')`$, isto é, $`d\mid(t-t')`$. Logo $`t=0,1,\dots,d-1`$ dão todas as classes, sem repetição. $`\blacksquare`$

**Procedimento.** Divida tudo por $`d`$: $`\frac adx\equiv\frac bd\pmod{\frac nd}`$. Multiplique pela inversa de $`\frac ad`$. Some $`\frac nd`$ até ter $`d`$ soluções.

### Corolário (cancelamento)

*Se $`ca\equiv cb\pmod n`$ e $`d=\text{mdc}(c,n)`$, então $`a\equiv b\pmod{\frac nd}`$. Em particular, se $`\text{mdc}(c,n)=1`$, pode-se cancelar $`c`$.*

**Demonstração.** $`n\mid c(a-b)`$ dá $`\frac nd\mid\frac cd(a-b)`$. Como $`\frac nd`$ e $`\frac cd`$ são primos entre si, $`\frac nd\mid(a-b)`$. $`\blacksquare`$

## 3. A cifra afim

A chave é um par $`(a,k)`$, e

```math
c\equiv am+k\pmod{26},\qquad m\equiv a^{-1}(c-k)\pmod{26}.
```

Para decifrar, é preciso que $`a^{-1}`$ exista: **$`\text{mdc}(a,26)=1`$**. Os valores possíveis são 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23 e 25. São 12, e o total de chaves é $`12\cdot26=312`$.

Se $`\text{mdc}(a,26)=d>1`$, letras diferentes têm a mesma cifra. Com $`a=2`$ e $`k=0`$, $`A=0`$ e $`N=13`$ viram, ambas, $`A`$. O destinatário não tem como saber qual era.

![Multiplicar por 5 embaralha; multiplicar por 4 perde letras](figura-1.png)

**Como quebrar.** Duas letras conhecidas bastam. Se $`m_1\to c_1`$ e $`m_2\to c_2`$, subtraindo, $`a(m_1-m_2)\equiv c_1-c_2`$: uma congruência linear.

## 4. Exemplos resolvidos

**Exemplo 1 (inversa por inspeção).** Ache a inversa de 7 módulo 26.

$`7\cdot15=105=4\cdot26+1`$. A inversa é 15.

**Exemplo 2 (sem inversa).** 6 tem inversa módulo 26?

Não: $`\text{mdc}(6,26)=2`$. Todo múltiplo de 6 é par, e $`6x\equiv1\pmod{26}`$ exigiria $`6x`$ ímpar.

**Exemplo 3 (uma solução).** Resolva $`5x\equiv7\pmod{11}`$.

$`5^{-1}\equiv9`$, pois $`45=44+1`$. $`x\equiv63\equiv8\pmod{11}`$. Conferindo: $`5\cdot8=40=33+7`$.

**Exemplo 4 (várias soluções).** Resolva $`6x\equiv15\pmod{21}`$.

$`d=3`$ e $`3\mid15`$. Dividindo: $`2x\equiv5\pmod7`$. A inversa de 2 é 4, e $`x\equiv20\equiv6\pmod7`$. Módulo 21: 6, 13 e 20.

**Exemplo 5 (sem solução).** Resolva $`3x\equiv8\pmod{15}`$.

$`\text{mdc}(3,15)=3`$ e $`3\nmid8`$. Não tem solução.

**Exemplo 6 (cifrar e decifrar).** Com $`(a,k)=(7,3)`$, cifre $`SOL`$ e decifre a primeira letra.

$`S=18`$: $`129\equiv25`$, $`Z`$. $`O=14`$: $`101\equiv23`$, $`X`$. $`L=11`$: $`80\equiv2`$, $`C`$. Resultado: $`ZXC`$. De volta: $`15(25-3)=330\equiv18`$, $`S`$.

**Exemplo 7 (ataque).** Em uma cifra afim, $`E\to K`$ e $`A\to G`$. Ache a chave.

$`A=0`$: $`k=6`$. $`E=4`$: $`4a+6\equiv10`$, ou $`4a\equiv4\pmod{26}`$. Como $`\text{mdc}(4,26)=2`$, há duas soluções: $`a\equiv1`$ e $`a\equiv14`$. Só 1 é permitido. A chave é $`(1,6)`$, uma cifra de César.

## 5. Erros comuns

- **Escrever $`\frac57`$ em uma conta modular.** Use a inversa.
- **Cancelar sem olhar o mdc.** $`4x\equiv4\pmod{26}`$ não dá só $`x\equiv1`$.
- **Dar uma solução quando há $`d`$.**
- **Achar que a existência da inversa depende de $`a`$ ser primo.** 9 tem inversa módulo 26. 13 não tem.
- **Deixar a inversa negativa** sem reduzir quando se pede entre 0 e $`n-1`$.

## 6. Resumo

- $`a^{-1}`$ existe módulo $`n`$ se, e somente se, $`\text{mdc}(a,n)=1`$. Calcula-se por Euclides estendido.
- $`ax\equiv b\pmod n`$ tem 0 ou $`d=\text{mdc}(a,n)`$ soluções.
- Cancelar $`c`$ troca o módulo $`n`$ por $`\frac{n}{\text{mdc}(c,n)}`$.
- A cifra afim exige $`\text{mdc}(a,26)=1`$.

## Questões

**Nível 1: conceitos**

1. Quais classes têm inversa em $`\mathbb Z_9`$ e em $`\mathbb Z_{20}`$?
2. Ache a inversa de cada elemento não nulo de $`\mathbb Z_7`$.
3. De $`6a\equiv6b\pmod{15}`$, o que se conclui?

**Nível 2: aplicação**

4. Calcule a inversa de 45 módulo 91 e a de 17 módulo 60.
5. Resolva: (a) $`2x\equiv20\pmod{32}`$; (b) $`9x\equiv12\pmod{33}`$; (c) $`10x\equiv3\pmod{25}`$.
6. Cifre $`PAZ`$ com a cifra afim de chave $`(5,8)`$ e dê a regra de decifragem.
7. Em uma cifra afim, $`D\to C`$ e $`G\to R`$. Ache a chave.

**Nível 3: demonstração**

8. Prove que, se $`a`$ e $`b`$ têm inversa módulo $`n`$, então $`ab`$ tem, e $`(ab)^{-1}\equiv b^{-1}a^{-1}`$.
9. Prove que, em $`\mathbb Z_n`$, com $`n>1`$, todo elemento não nulo ou tem inversa ou é divisor de zero, e nunca os dois.
10. (Wilson) Prove que, se $`p`$ é primo, então $`(p-1)!\equiv-1\pmod p`$. (Emparelhe cada elemento com a inversa.)

<details>
<summary><b>Gabarito comentado</b></summary>

1. $`\mathbb Z_9^{\ast}=\lbrace1,2,4,5,7,8\rbrace`$. $`\mathbb Z_{20}^{\ast}=\lbrace1,3,7,9,11,13,17,19\rbrace`$.
2. $`1\to1`$, $`2\to4`$, $`3\to5`$, $`4\to2`$, $`5\to3`$, $`6\to6`$.
3. $`\text{mdc}(6,15)=3`$: $`a\equiv b\pmod5`$.
4. $`45\cdot2=90\equiv-1`$, então a inversa é $`-2\equiv89`$. $`17\cdot53=901=60\cdot15+1`$: 53.
5. (a) $`d=2`$: $`x\equiv10\pmod{16}`$, isto é, 10 e 26. (b) $`d=3`$: $`3x\equiv4\pmod{11}`$, $`x\equiv16\equiv5`$; soluções 5, 16 e 27. (c) $`d=5\nmid3`$: sem solução.
6. $`P=15`$: $`83\equiv5`$, $`F`$. $`A`$: 8, $`I`$. $`Z=25`$: $`133\equiv3`$, $`D`$. $`FID`$. Decifragem: $`m\equiv21(c-8)`$, pois $`5\cdot21=105\equiv1`$.
7. $`3a+k\equiv2`$ e $`6a+k\equiv17`$. Subtraindo, $`3a\equiv15`$, e $`a\equiv5`$, pois $`\text{mdc}(3,26)=1`$. $`k\equiv2-15=-13\equiv13`$. Chave $`(5,13)`$.
8. $`(ab)(b^{-1}a^{-1})=a(bb^{-1})a^{-1}\equiv1`$.
9. Seja $`d=\text{mdc}(a,n)`$. Se $`d=1`$, há inversa, e $`ab\equiv0`$ dá $`b\equiv a^{-1}\cdot0=0`$: não é divisor de zero. Se $`d>1`$, $`a\cdot\frac nd=\frac ad\cdot n\equiv0`$, com $`\frac nd\not\equiv0`$, e não há inversa, pelo Teorema 1.
10. Os únicos com $`x\equiv x^{-1}`$, isto é, $`x^2\equiv1`$, são 1 e $`p-1`$ (Aula 15, Questão 9). Os outros se emparelham com a inversa, e cada par contribui com 1. Sobra $`1\cdot(p-1)\equiv-1`$. Para $`p=2`$, $`1\equiv-1`$.

</details>

## No computador

[`aula16.py`](aula16.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 15](../aula-15-classes-congruencia) | [Início](../README.md) | [Aula 17](../aula-17-teorema-fermat)
