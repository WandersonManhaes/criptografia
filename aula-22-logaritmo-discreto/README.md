# Aula 22 – Logaritmo discreto e troca de chaves

**Conteúdo:** ordem de um elemento, raízes primitivas, grupos cíclicos, logaritmo discreto, troca de chaves de Diffie-Hellman e cifra de ElGamal.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- calcular a ordem de um elemento módulo $`n`$ e reconhecer raízes primitivas;
- definir o logaritmo discreto e usar suas propriedades;
- executar a troca de chaves de Diffie-Hellman;
- cifrar e decifrar com ElGamal.

O RSA usa a dificuldade de fatorar. Há outra operação fácil de fazer e difícil de desfazer: a potência módulo um primo.

## 1. Ordem

### Definição

Se $`\text{mdc}(a,n)=1`$, a **ordem** de $`a`$ módulo $`n`$ é o menor inteiro $`t>0`$ com $`a^t\equiv1\pmod n`$. Ela existe, pelo teorema de Euler.

As potências de 3 módulo 11 são 3, 9, 5, 4, 1: ordem 5. As de 2 são 2, 4, 8, 5, 10, 9, 7, 3, 6, 1: ordem 10.

### Teorema 1

*Se $`t`$ é a ordem de $`a`$ módulo $`n`$, então $`a^k\equiv1\pmod n`$ se, e somente se, $`t\mid k`$. Em particular, $`t\mid\varphi(n)`$.*

**Demonstração.** Divida: $`k=tq+r`$, com $`0\le r<t`$. Então $`a^k\equiv(a^t)^qa^r\equiv a^r`$. Como $`t`$ é o menor expoente positivo que dá 1, $`a^r\equiv1`$ só quando $`r=0`$. A última parte vem de $`a^{\varphi(n)}\equiv1`$. $`\blacksquare`$

Consequência: $`a^i\equiv a^j`$ equivale a $`i\equiv j\pmod t`$. As potências $`1,a,\dots,a^{t-1}`$ são todas diferentes.

## 2. Raízes primitivas

### Definição

$`g`$ é **raiz primitiva** módulo $`n`$ se tem ordem $`\varphi(n)`$. Então as potências de $`g`$ percorrem **todo** $`\mathbb Z_n^{\ast}`$.

2 é raiz primitiva módulo 11; 3 não é. Módulo 8 não há nenhuma: 3, 5 e 7 têm ordem 2, e $`\varphi(8)=4`$.

**Fato (sem demonstração).** Há raízes primitivas módulo $`n>1`$ exatamente quando $`n`$ é 2, 4, $`p^k`$ ou $`2p^k`$, com $`p`$ primo ímpar. Módulo um primo, sempre há, e são $`\varphi(p-1)`$.

**Como testar.** Módulo $`p`$, a ordem divide $`p-1`$. Basta ver que $`g^{(p-1)/q}\not\equiv1`$ para cada **primo** $`q`$ que divide $`p-1`$.

**Linguagem de grupos.** $`\mathbb Z_n^{\ast}`$ com a multiplicação é um **grupo**: o produto é associativo, há neutro e todo elemento tem inverso. As potências de $`a`$ formam um **subgrupo**, com tantos elementos quanto a ordem de $`a`$. Se um só elemento gera tudo, o grupo é **cíclico**.

## 3. Logaritmo discreto

### Definição

Seja $`g`$ uma raiz primitiva módulo $`p`$. O **logaritmo discreto** de $`b`$ na base $`g`$ é o único $`x`$, com $`0\le x\le p-2`$, tal que $`g^x\equiv b\pmod p`$. Escreve-se $`x=\text{ind}_g(b)`$.

Módulo 13, com base 2:

| $`b`$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $`\text{ind}_2(b)`$ | 0 | 1 | 4 | 2 | 9 | 5 | 11 | 3 | 8 | 10 | 7 | 6 |

As propriedades lembram as dos logaritmos, com as contas feitas **em outro módulo**, $`p-1`$:

```math
\text{ind}(bc)\equiv\text{ind}(b)+\text{ind}(c),\qquad\text{ind}(b^k)\equiv k\,\text{ind}(b)\pmod{p-1}.
```

![O logaritmo comum é regular; o discreto, não](figura-1.png)

**Por que é difícil.** A função real $`2^x`$ cresce, e dá para se aproximar da resposta. Módulo $`p`$, as potências saltam sem padrão visível. Calcular $`g^x`$ leva cerca de $`2\log_2x`$ passos. Para o caminho de volta, não se conhece método eficiente em geral.

**Um método melhor que tentar tudo** (Shanks, passos de bebê e de gigante). Seja $`m=\lceil\sqrt{p-1}\rceil`$. Escreva $`x=im+j`$, com $`0\le i,j<m`$. Então $`g^j\equiv b\,(g^{-m})^i`$. Guarde os $`m`$ valores de $`g^j`$ e procure uma coincidência. São cerca de $`2\sqrt p`$ passos em vez de $`p`$. Para $`p`$ de 2048 bits, ainda impossível.

## 4. Diffie-Hellman

Alice e Bob querem um segredo comum e só têm um canal aberto (Aula 9). São públicos um primo $`p`$ e uma raiz primitiva $`g`$.

1. Alice sorteia $`a`$ e envia $`A\equiv g^a`$.
2. Bob sorteia $`b`$ e envia $`B\equiv g^b`$.
3. Alice calcula $`B^a`$. Bob calcula $`A^b`$.

Os dois obtêm $`s\equiv g^{ab}\pmod p`$. Quem escuta vê $`p`$, $`g`$, $`A`$ e $`B`$. Para achar $`s`$, não se conhece caminho geral melhor do que calcular um logaritmo discreto.

**O que falta: autenticação.** Um intruso no meio pode combinar um segredo com Alice e outro com Bob e retransmitir tudo. Por isso, os valores trocados são **assinados**.

## 5. ElGamal

Taher ElGamal (1985) transformou a ideia em cifra.

- **Chaves de Bob:** privada $`a`$; pública $`(p,g,A)`$, com $`A\equiv g^a`$.
- **Cifrar $`m`$:** sorteie $`k`$ e envie $`(c_1,c_2)`$, com $`c_1\equiv g^k`$ e $`c_2\equiv m\,A^k`$.
- **Decifrar:** $`s\equiv c_1^a`$ e $`m\equiv c_2\,s^{-1}`$.

**Funciona** porque $`c_1^a\equiv g^{ka}\equiv A^k`$.

Com $`k`$ novo a cada vez, a mesma mensagem tem cifras diferentes. O preço é a cifra ter o dobro do tamanho. **Nunca repita** o valor de $`k`$ (Questão 9).

O padrão de assinatura DSA e a criptografia de **curvas elípticas** seguem a mesma linha. Nas curvas, troca-se $`\mathbb Z_p^{\ast}`$ por outro grupo, em que o logaritmo é ainda mais difícil, e chaves de 256 bits bastam. É o que protege a maior parte das conexões da internet hoje.

## 6. Exemplos resolvidos

**Exemplo 1 (ordem).** Ache a ordem de 7 módulo 15.

$`7,\ 49\equiv4,\ 28\equiv13,\ 91\equiv1`$: ordem 4. De fato, $`4\mid\varphi(15)=8`$.

**Exemplo 2 (teste).** Mostre que 5 é raiz primitiva módulo 23.

$`22=2\cdot11`$. $`5^2=25\equiv2\ne1`$. $`5^{11}=(5^2)^5\cdot5\equiv32\cdot5=160\equiv22\neq1`$. A ordem não é 1, 2 nem 11. É 22.

**Exemplo 3 (equação com índices).** Resolva $`7x\equiv5\pmod{13}`$ com a tabela.

$`11+\text{ind}(x)\equiv9\pmod{12}`$: $`\text{ind}(x)\equiv10`$, e $`x=10`$. Conferindo: $`70=65+5`$.

**Exemplo 4 (potência com índices).** Resolva $`x^3\equiv8\pmod{13}`$.

$`3\,\text{ind}(x)\equiv3\pmod{12}`$: $`\text{ind}(x)\equiv1,5,9`$. $`x\equiv2,6,5`$.

**Exemplo 5 (Diffie-Hellman).** $`p=23`$, $`g=5`$, $`a=7`$ e $`b=13`$. Ache o segredo.

$`A\equiv5^7\equiv17`$ e $`B\equiv5^{13}\equiv21`$. $`s\equiv21^7\equiv17^{13}\equiv10`$.

**Exemplo 6 (Shanks).** Resolva $`2^x\equiv18\pmod{29}`$.

$`m=6`$. Bebês: $`2^0,\dots,2^5\equiv1,2,4,8,16,3`$. Gigante: $`2^6\equiv6`$, e $`6^{-1}\equiv5`$. $`18`$ não está na lista. $`18\cdot5=90\equiv3=2^5`$. $`x=1\cdot6+5=11`$.

**Exemplo 7 (ElGamal).** $`p=29`$, $`g=2`$, $`a=12`$. Cifre $`m=10`$ com $`k=5`$ e decifre.

$`A\equiv2^{12}\equiv7`$. $`c_1\equiv2^5\equiv3`$. $`A^5\equiv16`$, e $`c_2\equiv160\equiv15`$. Envia-se $`(3,15)`$. Decifrando: $`s\equiv3^{12}\equiv16`$; $`16^{-1}\equiv20`$; $`15\cdot20=300\equiv10`$.

## 7. Erros comuns

- **Fazer contas de índice módulo $`p`$.** É módulo $`p-1`$.
- **Achar que $`a^{\varphi(n)}\equiv1`$ significa que a ordem é $`\varphi(n)`$.** A ordem pode ser um divisor.
- **Supor que Diffie-Hellman autentica as pessoas.**
- **Usar primo pequeno ou $`p-1`$ só com fatores pequenos.** Nesse último caso, há um método rápido (Pohlig e Hellman).

## 8. Resumo

- A ordem de $`a`$ divide $`\varphi(n)`$. Raiz primitiva é a de ordem $`\varphi(n)`$.
- $`\text{ind}_g(b)`$ é o expoente $`x`$ com $`g^x\equiv b\pmod p`$. Fácil de conferir, difícil de achar.
- Diffie-Hellman: $`s\equiv(g^b)^a\equiv(g^a)^b`$.
- ElGamal: $`(g^k,\,mA^k)`$.

## Questões

**Nível 1: conceitos**

1. Ache as ordens: (a) de 3 módulo 8; (b) de 5 módulo 16; (c) de 7 módulo 20.
2. Ache as raízes primitivas módulo 7 e módulo 18.
3. Quais podem ser as ordens dos elementos módulo 23?

**Nível 2: aplicação**

4. Use a tabela da Seção 3 para resolver: (a) $`5x\equiv11\pmod{13}`$; (b) $`x^2\equiv10\pmod{13}`$.
5. Diffie-Hellman com $`p=29`$, $`g=2`$, $`a=5`$ e $`b=12`$. Ache $`A`$, $`B`$ e $`s`$.
6. ElGamal com $`p=23`$, $`g=5`$ e $`a=6`$. Cifre $`m=12`$ com $`k=3`$ e confira.
7. Ache o logaritmo discreto de 20 na base 5, módulo 23.

**Nível 3: demonstração**

8. Prove que, se $`a`$ tem ordem $`t`$, então $`a^k`$ tem ordem $`\frac{t}{\text{mdc}(t,k)}`$. Conclua que, havendo uma raiz primitiva módulo $`p`$, há $`\varphi(p-1)`$.
9. Em ElGamal, duas mensagens $`m_1`$ e $`m_2`$ foram cifradas com o mesmo $`k`$. Mostre que quem descobre $`m_1`$ descobre $`m_2`$.
10. Seja $`g`$ uma raiz primitiva módulo um primo ímpar $`p`$. Prove que $`g^{(p-1)/2}\equiv-1\pmod p`$, e que $`b`$ é um quadrado módulo $`p`$ se, e só se, $`\text{ind}_g(b)`$ é par.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) 2. (b) 4: $`5,9,13,1`$. (c) 4: $`7,9,3,1`$.
2. Módulo 7: 3 e 5. Módulo 18: 5 e 11.
3. Os divisores de 22: 1, 2, 11 e 22.
4. (a) $`9+\text{ind}(x)\equiv7`$, $`\text{ind}(x)\equiv10`$: $`x=10`$. (b) $`2\,\text{ind}(x)\equiv10\pmod{12}`$: $`\text{ind}(x)\equiv5`$ ou 11: $`x=6`$ ou 7.
5. $`A=3`$, $`B=7`$ e $`s=16`$.
6. $`A\equiv5^6\equiv8`$. $`c_1\equiv125\equiv10`$. $`8^3=512\equiv6`$, $`c_2\equiv72\equiv3`$. Decifrando: $`10^6\equiv6`$, $`6^{-1}\equiv4`$, $`3\cdot4=12`$.
7. 5, pois $`5^4\equiv4`$ e $`5^5\equiv20`$.
8. $`(a^k)^j\equiv1`$ equivale a $`t\mid kj`$. Com $`d=\text{mdc}(t,k)`$, equivale a $`\frac td\mid\frac kdj`$, isto é, $`\frac td\mid j`$. O menor $`j`$ é $`\frac td`$. As raízes primitivas são as potências $`g^k`$ com $`\text{mdc}(k,p-1)=1`$: são $`\varphi(p-1)`$.
9. $`c_2\equiv m_1A^k`$ e $`c_2'\equiv m_2A^k`$. Então $`A^k\equiv c_2m_1^{-1}`$ e $`m_2\equiv c_2'\,m_1\,c_2^{-1}`$.
10. $`x=g^{(p-1)/2}`$ tem $`x^2\equiv1`$ e $`x\not\equiv1`$, pois a ordem de $`g`$ é $`p-1`$. Logo $`x\equiv-1`$. Se $`\text{ind}(b)=2j`$, $`b\equiv(g^j)^2`$. Se $`b\equiv c^2`$, $`\text{ind}(b)\equiv2\,\text{ind}(c)\pmod{p-1}`$, e $`p-1`$ é par: $`\text{ind}(b)`$ é par.

</details>

## No computador

[`aula22.py`](aula22.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 21](../aula-21-rsa) | [Início](../README.md)
