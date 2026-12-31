# Aula 20 – Teorema chinês dos restos

**Conteúdo:** sistemas de congruências, teorema chinês do resto, contas com números grandes em partes e partilha de segredo.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- enunciar, demonstrar e aplicar o teorema chinês do resto;
- resolver sistemas pelos métodos da substituição e da fórmula;
- dividir uma conta módulo $`n`$ em contas menores;
- montar um esquema de partilha de segredo.

## 1. Um problema antigo

Um manual chinês atribuído a Sun Zi, escrito entre os séculos III e V, propõe: um número deixa resto 2 na divisão por 3, resto 3 na divisão por 5 e resto 2 na divisão por 7. Qual é o número?

```math
x\equiv2\pmod3,\qquad x\equiv3\pmod5,\qquad x\equiv2\pmod7 .
```

A menor resposta positiva é 23.

## 2. O teorema

### Teorema 1 (chinês do resto)

*Sejam $`m_1,\dots,m_k`$ positivos e primos entre si **dois a dois**, e $`M=m_1m_2\cdots m_k`$. Para quaisquer inteiros $`a_1,\dots,a_k`$, o sistema*

```math
x\equiv a_1\pmod{m_1},\quad\dots,\quad x\equiv a_k\pmod{m_k}
```

*tem solução, e ela é única módulo $`M`$.*

**Demonstração.** *Existência.* Seja $`M_i=\frac M{m_i}`$, o produto dos **outros** módulos. Como $`\text{mdc}(M_i,m_i)=1`$, existe $`y_i`$ com $`M_iy_i\equiv1\pmod{m_i}`$. Tome

```math
x=a_1M_1y_1+a_2M_2y_2+\cdots+a_kM_ky_k .
```

Módulo $`m_i`$, todas as parcelas somem, exceto a de índice $`i`$, porque $`m_i`$ divide $`M_j`$ para $`j\neq i`$. Sobra $`a_iM_iy_i\equiv a_i`$.

*Unicidade.* Se $`x`$ e $`x'`$ são soluções, cada $`m_i`$ divide $`x-x'`$. Como são primos entre si dois a dois, o produto $`M`$ divide $`x-x'`$ (Aula 12, Questão 9). $`\blacksquare`$

**O caso do início.** $`M=105`$; $`M_1=35`$, $`M_2=21`$, $`M_3=15`$. As inversas são $`y_1=2`$ (pois $`35\equiv2`$), $`y_2=1`$ e $`y_3=1`$. Então $`x=2\cdot35\cdot2+3\cdot21+2\cdot15=233\equiv23\pmod{105}`$.

![Cada número de 0 a 34 em uma casa](figura-1.png)

**Leitura.** Com módulos 5 e 7, cada número de 0 a 34 tem um par de restos só seu. A tabela $`5\times7`$ fica inteira, sem repetição. O número e o par de restos são a **mesma informação**.

## 3. Resolver por substituição

Para poucos módulos, costuma ser mais rápido.

$`x\equiv2\pmod5`$ e $`x\equiv3\pmod{11}`$: escreva $`x=11t+3`$. Então $`11t+3\equiv2\pmod5`$, ou $`t\equiv-1\equiv4`$. $`x=47`$, e a solução é $`x\equiv47\pmod{55}`$.

**Módulos não primos entre si.** O sistema $`x\equiv a\pmod m`$, $`x\equiv b\pmod n`$ tem solução se, e só se, $`\text{mdc}(m,n)\mid(a-b)`$. Nesse caso, ela é única módulo $`\text{mmc}(m,n)`$.

## 4. Contas em partes

Para calcular módulo $`n=pq`$, calcule módulo $`p`$ e módulo $`q`$ e junte.

**Um caso.** $`2^{100}\bmod77`$. Módulo 7: $`2^3\equiv1`$ e $`100\equiv1\pmod3`$, dá 2. Módulo 11: $`2^{10}\equiv1`$, dá 1. O sistema $`x\equiv2\pmod7`$, $`x\equiv1\pmod{11}`$ dá $`x\equiv23\pmod{77}`$.

É assim que se decifra o RSA na prática: trabalhar com metade dos algarismos torna a conta cerca de 4 vezes mais rápida.

## 5. Partilha de segredo

Um cofre deve abrir com quaisquer **duas** de três pessoas, e não com uma só.

**Esquema.** Escolha módulos primos entre si, $`m_1<m_2<m_3`$, e um segredo $`S`$ com

```math
m_3<S<m_1m_2 .
```

A pessoa $`i`$ recebe $`s_i=S\bmod m_i`$ (e o módulo). Duas pessoas resolvem um sistema módulo $`m_im_j\ge m_1m_2>S`$ e acham $`S`$. Uma só conhece um resto, e há vários candidatos.

**Um caso.** Módulos 11, 13 e 17, com $`17<S<143`$. Para $`S=100`$, as partes são 1, 9 e 15. As duas primeiras: $`x\equiv1\pmod{11}`$, $`x\equiv9\pmod{13}`$, que dá 100. Só com a segunda, restam 9, 22, 35, ..., 139. Descontados os valores proibidos, são 10 candidatos.

É a ideia do esquema de Mignotte (1983). Em aplicações reais, os números são enormes. O esquema mais usado, o de Shamir (1979), emprega polinômios.

## 6. Exemplos resolvidos

**Exemplo 1 (dois módulos).** Resolva $`x\equiv3\pmod8`$, $`x\equiv4\pmod9`$.

$`x=9t+4`$; $`9t+4\equiv3\pmod8`$ dá $`t\equiv-1\equiv7`$. $`x\equiv67\pmod{72}`$.

**Exemplo 2 (três módulos).** Resolva $`x\equiv1\pmod4`$, $`x\equiv2\pmod5`$, $`x\equiv3\pmod7`$.

Repare: $`x+3`$ é múltiplo de 4 e de 5. $`x=20t-3`$. Módulo 7: $`6t-3\equiv3`$, $`t\equiv1`$. $`x\equiv17\pmod{140}`$.

**Exemplo 3 (fórmula).** Resolva $`x\equiv6\pmod{11}`$, $`x\equiv3\pmod{13}`$ pela fórmula.

$`M_1=13`$, com $`13\equiv2`$ e $`y_1=6`$. $`M_2=11`$, com $`11\cdot6=66\equiv1\pmod{13}`$, $`y_2=6`$. $`x=6\cdot78+3\cdot66=666\equiv94\pmod{143}`$.

**Exemplo 4 (sem solução).** Resolva $`x\equiv1\pmod4`$, $`x\equiv2\pmod6`$.

O primeiro exige $`x`$ ímpar. O segundo, par. Não há solução: $`\text{mdc}(4,6)=2\nmid1`$.

**Exemplo 5 (com mdc maior que 1).** Resolva $`x\equiv5\pmod6`$, $`x\equiv3\pmod8`$.

$`\text{mdc}=2`$ divide $`5-3`$. Entre 3, 11, 19, 27, o que deixa resto 5 por 6 é 11. $`x\equiv11\pmod{24}`$.

**Exemplo 6 (raízes de 1).** Ache todas as soluções de $`x^2\equiv1\pmod{77}`$.

$`x\equiv\pm1\pmod7`$ e $`x\equiv\pm1\pmod{11}`$: quatro sistemas. As soluções são 1, 34, 43 e 76. Pela Aula 18, Questão 9, 34 entrega um fator: $`\text{mdc}(33,77)=11`$.

**Exemplo 7 (contagem).** Em fila de 20, sobram 7 alunos. Em fila de 33, sobram 9. Quantos são, se há menos de 600?

$`x=33t+9`$; $`13t+9\equiv7\pmod{20}`$; $`13t\equiv18`$. A inversa de 13 é 17, e $`t\equiv306\equiv6`$. $`x=207`$. O próximo seria 867. São 207.

## 7. Erros comuns

- **Aplicar o teorema com módulos que não são primos entre si dois a dois.** $`\text{mdc}(6,10,15)=1`$, mas os pares têm fator comum.
- **Usar a inversa de $`M_i`$ no módulo errado.** É módulo $`m_i`$.
- **Dar a resposta como um número só.** É uma classe módulo $`M`$.
- **Somar os módulos em vez de multiplicar.**

## 8. Resumo

- Com módulos primos entre si dois a dois, os restos determinam o número módulo o produto.
- $`x=\sum a_iM_iy_i`$, com $`M_i=\frac M{m_i}`$ e $`y_i\equiv M_i^{-1}\pmod{m_i}`$.
- Uma conta módulo $`pq`$ se divide em uma módulo $`p`$ e outra módulo $`q`$.
- Partes de um segredo podem ser restos: duas bastam e uma não.

## Questões

**Nível 1: conceitos**

1. Resolva $`x\equiv2\pmod3`$, $`x\equiv1\pmod8`$.
2. Para quais pares o teorema se aplica: $`(9,14)`$, $`(12,15)`$, $`(16,81)`$?
3. Quantos inteiros entre 0 e 999 deixam resto 3 por 8 e resto 7 por 25?

**Nível 2: aplicação**

4. Resolva $`x\equiv1\pmod4`$, $`x\equiv5\pmod7`$, $`x\equiv4\pmod9`$.
5. Ache o menor número positivo que deixa resto 1 por 2, por 3 e por 5 e é múltiplo de 7.
6. No esquema da Seção 5, as pessoas 1 e 3 têm as partes 1 (módulo 11) e 15 (módulo 17). Recupere o segredo.
7. Calcule $`3^{100}\bmod35`$ em partes.

**Nível 3: demonstração**

8. Prove que o sistema $`x\equiv a\pmod m`$, $`x\equiv b\pmod n`$ tem solução se, e somente se, $`\text{mdc}(m,n)\mid(a-b)`$.
9. Prove que, se $`n=pq`$, com $`p`$ e $`q`$ primos ímpares distintos, $`x^2\equiv1\pmod n`$ tem exatamente 4 soluções módulo $`n`$.
10. Dê outra demonstração de $`\varphi(mn)=\varphi(m)\varphi(n)`$, com $`\text{mdc}(m,n)=1`$, usando o teorema chinês.

<details>
<summary><b>Gabarito comentado</b></summary>

1. $`x=8t+1`$; $`2t+1\equiv2\pmod3`$, $`t\equiv2`$. $`x\equiv17\pmod{24}`$.
2. $`(9,14)`$ e $`(16,81)`$. $`\text{mdc}(12,15)=3`$.
3. A solução é única módulo 200, e há 5 blocos de 200: 5 inteiros.
4. $`x\equiv229\pmod{252}`$. De fato, $`229=4\cdot57+1=7\cdot32+5=9\cdot25+4`$.
5. $`x\equiv1\pmod{30}`$ e $`x\equiv0\pmod7`$: 31, 61, 91. É 91.
6. $`x=17t+15`$; $`6t+4\equiv1\pmod{11}`$; $`6t\equiv8`$; a inversa de 6 é 2: $`t\equiv5`$. $`x=100`$.
7. Módulo 5, $`3^4\equiv1`$: dá 1. Módulo 7, $`100\equiv4\pmod6`$ e $`3^4=81\equiv4`$. $`x\equiv1\pmod5`$ e $`x\equiv4\pmod7`$: 11.
8. $`x=a+ms`$ é solução se $`ms\equiv b-a\pmod n`$, uma congruência linear em $`s`$. Pelo Teorema 2 da Aula 16, há solução se, e só se, $`\text{mdc}(m,n)\mid(b-a)`$.
9. $`n\mid x^2-1`$ equivale a $`p\mid x^2-1`$ e $`q\mid x^2-1`$, ou $`x\equiv\pm1\pmod p`$ e $`x\equiv\pm1\pmod q`$. Como $`p`$ e $`q`$ são ímpares, $`1\not\equiv-1`$ em cada módulo. São 4 pares de sinais, e cada um dá uma solução módulo $`n`$, todas diferentes.
10. O teorema dá uma correspondência um a um entre os $`x`$ de 0 a $`mn-1`$ e os pares $`(x\bmod m,\,x\bmod n)`$. E $`x`$ é primo com $`mn`$ se, e só se, é primo com $`m`$ e com $`n`$, o que só depende dos restos. O número de pares desse tipo é $`\varphi(m)\varphi(n)`$.

</details>

## No computador

[`aula20.py`](aula20.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 19](../aula-19-teorema-euler) | [Início](../README.md) | [Aula 21](../aula-21-rsa)
