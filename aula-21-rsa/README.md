# Aula 21 – RSA

**Conteúdo:** geração de chaves, cifragem e decifragem no RSA, demonstração de que funciona, assinatura digital, cuidados práticos e segurança.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- gerar um par de chaves RSA e usá-lo para cifrar e decifrar;
- demonstrar que a decifragem recupera a mensagem;
- assinar e verificar uma mensagem;
- explicar em que se apoia a segurança e quais erros de uso a destroem.

Aqui se juntam as aulas 10 a 20: primos, Euclides estendido, potências modulares, Fermat, Euler e o teorema chinês.

## 1. O algoritmo

### Chaves

1. Sorteie dois primos grandes e distintos, $`p`$ e $`q`$.
2. Calcule $`n=pq`$ e $`\varphi(n)=(p-1)(q-1)`$.
3. Escolha $`e`$ com $`1<e<\varphi(n)`$ e $`\text{mdc}(e,\varphi(n))=1`$.
4. Calcule $`d\equiv e^{-1}\pmod{\varphi(n)}`$, pelo algoritmo estendido.

**Pública:** $`(n,e)`$. **Privada:** $`d`$. Os primos e $`\varphi(n)`$ também ficam em segredo.

### Uso

A mensagem é um inteiro $`m`$, com $`0\le m<n`$.

```math
\text{cifrar: } c\equiv m^e\pmod n,\qquad\text{decifrar: } m\equiv c^d\pmod n .
```

![Quem sabe o quê no RSA](figura-1.png)

**O par da Aula 9.** $`(n,e)=(33,3)`$ vem de $`p=3`$ e $`q=11`$. $`\varphi(33)=20`$ e $`3\cdot7=21\equiv1\pmod{20}`$. Por isso $`d=7`$.

## 2. Por que funciona

### Teorema 1

*Com as chaves acima, $`m^{ed}\equiv m\pmod n`$ para **todo** inteiro $`m`$.*

**Demonstração.** $`ed=1+k(p-1)(q-1)`$, com $`k\ge0`$ inteiro. Módulo $`p`$:

- se $`p\nmid m`$, então $`m^{ed}=m\cdot(m^{p-1})^{k(q-1)}\equiv m`$, por Fermat;
- se $`p\mid m`$, os dois lados são 0.

Logo $`p\mid(m^{ed}-m)`$. Do mesmo modo, $`q\mid(m^{ed}-m)`$. Como $`p`$ e $`q`$ são primos distintos, $`pq`$ divide $`m^{ed}-m`$. $`\blacksquare`$

Com o teorema de Euler sai em uma linha, mas só para $`\text{mdc}(m,n)=1`$. Esta demonstração vale sempre.

## 3. Um exemplo completo

**Chaves.** $`p=43`$, $`q=61`$, $`n=2623`$, $`\varphi(n)=42\cdot60=2520`$. Escolho $`e=11`$, primo com 2520. Pelo algoritmo estendido, $`2520=11\cdot229+1`$, então $`11\cdot(-229)\equiv1`$ e $`d=2520-229=2291`$.

**Mensagem.** $`OI`$: $`O=14`$ e $`I=08`$ formam $`m=1408<2623`$.

**Cifrar.** $`11=8+2+1`$. Módulo 2623: $`m^2\equiv2099`$, $`m^4\equiv1784`$, $`m^8\equiv957`$. $`c\equiv957\cdot2099\cdot1408\equiv65`$.

**Decifrar com o teorema chinês.** Quem tem $`p`$ e $`q`$ trabalha em partes. Expoentes: $`2291\equiv23\pmod{42}`$ e $`2291\equiv11\pmod{60}`$.

```math
65^{2291}\equiv22^{23}\equiv32\pmod{43},\qquad65^{2291}\equiv4^{11}\equiv5\pmod{61}.
```

O sistema $`x\equiv32\pmod{43}`$, $`x\equiv5\pmod{61}`$ dá $`x=1408`$. De volta a $`OI`$.

## 4. Assinatura digital

As operações podem ser feitas na ordem inversa. Para **assinar** $`h`$, Bob calcula $`s\equiv h^d\pmod n`$. Qualquer pessoa **verifica**: $`s^e\equiv h\pmod n`$. Só Bob, que conhece $`d`$, poderia ter criado $`s`$.

Na prática, $`h`$ é o **hash** da mensagem (Aula 3). A assinatura garante

- **autenticidade:** veio de Bob;
- **integridade:** se a mensagem mudar, o hash muda;
- **irretratabilidade:** Bob não pode negar que assinou.

Ela **não** garante sigilo. E não impede que alguém reenvie a mesma mensagem assinada. Contra isso, incluem-se data ou número de ordem.

## 5. O RSA "de livro" não é seguro

Usar $`m^e`$ diretamente tem falhas:

- **é determinístico:** a mesma mensagem dá sempre a mesma cifra. Se as respostas possíveis são só "sim" e "não", basta cifrar as duas com a chave pública e comparar;
- **mensagens pequenas com $`e`$ pequeno:** se $`m^e<n`$, não há redução, e basta extrair a raiz comum;
- **é multiplicativo:** $`E(m_1)E(m_2)\equiv E(m_1m_2)`$, e isso permite manipular cifras.

O remédio é o **preenchimento aleatório** da mensagem antes da potência, em formatos padronizados: OAEP para cifrar e PSS para assinar. Em programas reais, use bibliotecas consolidadas. O código desta aula é didático.

## 6. Em que se apoia a segurança

O atacante conhece $`n`$, $`e`$ e $`c`$. Se fatorar $`n`$, calcula $`\varphi(n)`$ e $`d`$. Não se conhece ataque geral melhor do que fatorar. Também **não se provou** que fatorar seja necessário, nem que fatorar seja difícil: é a experiência de décadas.

- **Recorde público de fatoração de um desafio RSA (até dezembro de 2026):** RSA-260, com 260 algarismos (862 bits), anunciado em setembro de 2026. O anterior, RSA-250 (829 bits), era de fevereiro de 2020.
- **Tamanho em uso:** pelo menos 2048 bits, 617 algarismos.
- **Escolha dos primos:** aleatórios e não muito próximos. Se $`p`$ e $`q`$ são próximos, o método de Fermat os acha (Exemplo 6).
- **Computador quântico:** o algoritmo de Shor (1994) fatoraria em tempo polinomial em uma máquina grande e estável o bastante, que ainda não existe. Por precaução, o NIST publicou em agosto de 2024 os primeiros padrões de criptografia pós-quântica.

## 7. Exemplos resolvidos

**Exemplo 1 (chaves).** Com $`p=5`$, $`q=17`$ e $`e=3`$, ache $`d`$.

$`\varphi=64`$. $`3d\equiv1\pmod{64}`$: $`3\cdot43=129`$. $`d=43`$.

**Exemplo 2 (cifrar).** Com $`(n,e)=(85,3)`$, cifre $`m=9`$.

$`729=8\cdot85+49`$: $`c=49`$.

**Exemplo 3 (decifrar em partes).** Decifre $`c=49`$.

$`43\equiv3\pmod4`$ e $`43\equiv11\pmod{16}`$. Módulo 5: $`4^3=64\equiv4`$. Módulo 17: $`49\equiv15\equiv-2`$ e $`(-2)^{11}=-2048\equiv9`$. $`x\equiv4\pmod5`$, $`x\equiv9\pmod{17}`$: 9.

**Exemplo 4 (expoente proibido).** Com $`p=5`$ e $`q=17`$, por que $`e=6`$ não serve?

$`\text{mdc}(6,64)=2`$. Não há $`d`$, e mensagens diferentes têm a mesma cifra: $`2^6=64`$ e $`(-2)^6=64`$, ou seja, $`E(2)=E(83)`$.

**Exemplo 5 (raiz comum).** Com $`(n,e)=(2773,3)`$, interceptou-se $`c=1728`$. Ache $`m`$ sem fatorar.

$`1728=12^3`$. Se $`m`$ é pequeno, $`m=12`$.

**Exemplo 6 (primos próximos).** Fatore $`n=8051`$.

Procure $`n=x^2-y^2`$, a partir de $`x=\lceil\sqrt{8051}\rceil=90`$. $`90^2-8051=49=7^2`$. $`n=(90-7)(90+7)=83\cdot97`$.

**Exemplo 7 (assinar).** Com as chaves da Seção 3, assine $`h=100`$ e verifique.

$`s\equiv100^{2291}\equiv1056\pmod{2623}`$. Verificação: $`1056^{11}\equiv100`$.

## 8. Erros comuns

- **Calcular $`d`$ como inversa de $`e`$ módulo $`n`$.** É módulo $`\varphi(n)`$.
- **Usar $`m\ge n`$.** Só se recupera $`m\bmod n`$. Mensagens longas usam o esquema híbrido (Aula 9).
- **Dizer que a segurança do RSA está provada.**
- **Cifrar com a própria chave privada para ter sigilo.** Todos têm a pública e leem.
- **Escolher $`p=q`$.** Além de fácil de fatorar ($`\sqrt n`$), $`\varphi(p^2)\ne(p-1)^2`$.

## 9. Resumo

- $`n=pq`$, $`ed\equiv1\pmod{\varphi(n)}`$. $`c\equiv m^e`$ e $`m\equiv c^d`$.
- Funciona por causa do teorema de Fermat, aplicado a $`p`$ e a $`q`$.
- Assinar é usar a chave privada. Verificar é usar a pública.
- A segurança depende da dificuldade de fatorar e do preenchimento correto.

## Questões

**Nível 1: conceitos**

1. Com $`p=5`$, $`q=11`$ e $`e=3`$, ache $`d`$ e cifre $`m=8`$.
2. Alice quer mandar a Bob uma mensagem sigilosa e assinada. Que chaves ela usa, e para quê?
3. Por que não se pode publicar $`\varphi(n)`$?

**Nível 2: aplicação**

4. A chave pública é $`(187,7)`$, e interceptou-se $`c=93`$. Quebre a cifra.
5. Com as chaves da Questão 1, assine $`h=2`$ e verifique.
6. Os módulos de duas pessoas são 2623 e 3053. Mostre que ambos podem ser fatorados sem esforço.
7. Uma loja cifra o número de uma senha de 4 algarismos com RSA de livro e chave de 2048 bits. Como descobrir a senha?

**Nível 3: demonstração**

8. Um servidor decifra qualquer cifra, menos $`c`$. Mostre como obter $`m`$ pedindo que ele decifre $`c'\equiv c\cdot r^e`$, com $`\text{mdc}(r,n)=1`$.
9. A mesma mensagem $`m`$, prima com $`n`$, foi cifrada com o mesmo $`n`$ e expoentes $`e_1`$ e $`e_2`$ primos entre si. Mostre que se acha $`m`$ sem fatorar $`n`$.
10. Prove que, para $`p`$, $`q`$ e $`e`$ ímpares, há pelo menos 9 mensagens com $`m^e\equiv m\pmod n`$.

<details>
<summary><b>Gabarito comentado</b></summary>

1. $`\varphi=40`$, $`d=27`$, pois $`81\equiv1`$. $`8^3=512\equiv17\pmod{55}`$.
2. Cifra a mensagem com a chave **pública de Bob** e assina o hash com a **privada dela**. Bob decifra com a privada dele e verifica com a pública de Alice.
3. Com $`\varphi(n)`$, qualquer um calcula $`d`$, ou fatora $`n`$ (Aula 19).
4. $`187=11\cdot17`$, $`\varphi=160`$, $`d=23`$ ($`7\cdot23=161`$). $`93\equiv5\pmod{11}`$ e $`23\equiv3\pmod{10}`$: $`125\equiv4`$. $`93\equiv8\pmod{17}`$ e $`23\equiv7\pmod{16}`$: $`8^7\equiv15`$. $`x\equiv4\pmod{11}`$ e $`x\equiv15\pmod{17}`$: $`m=15`$.
5. $`s\equiv2^{27}\equiv18\pmod{55}`$. $`18^3=5832=106\cdot55+2`$.
6. $`\text{mdc}(2623,3053)=43`$. $`2623=43\cdot61`$ e $`3053=43\cdot71`$.
7. Cifrando, com a chave pública, os 10 000 valores possíveis e comparando. O tamanho da chave não ajuda. Falta o preenchimento aleatório.
8. A resposta é $`c'^d\equiv c^dr^{ed}\equiv mr`$. Multiplica-se por $`r^{-1}`$.
9. Pelo algoritmo estendido, $`e_1x+e_2y=1`$. Então $`c_1^x\,c_2^y\equiv m^{e_1x+e_2y}=m`$. O expoente negativo usa a inversa da cifra, que existe porque $`\text{mdc}(m,n)=1`$.
10. Se $`m\equiv0,1`$ ou $`-1`$ módulo $`p`$, então $`m^e\equiv m\pmod p`$, pois $`e`$ é ímpar. Idem módulo $`q`$. Pelo teorema chinês, os $`3\cdot3`$ pares dão 9 valores diferentes de $`m`$ módulo $`n`$.

</details>

## No computador

[`aula21.py`](aula21.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 20](../aula-20-teorema-chines) | [Início](../README.md) | [Aula 22](../aula-22-logaritmo-discreto)
