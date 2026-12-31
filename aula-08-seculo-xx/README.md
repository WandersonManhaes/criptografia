# Aula 8 – Século XX: máquinas, sigilo perfeito e cifras de bloco

**Conteúdo:** cifra ADFGVX, telegrama Zimmermann, chave de uso único e sigilo perfeito, máquina Enigma, operação XOR, cifras de bloco, DES e AES.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- explicar por que a chave de uso único é inquebrável e por que é pouco prática;
- calcular o número de configurações da máquina Enigma;
- usar a operação XOR para cifrar bits;
- descrever o que é uma cifra de bloco e por que o DES foi substituído pelo AES.

## 1. A Primeira Guerra Mundial (1914-1918)

**O telegrama Zimmermann.** Em janeiro de 1917, o ministro alemão das Relações Exteriores propôs ao México uma aliança contra os Estados Unidos. Os britânicos interceptaram e decifraram o telegrama. Sua divulgação ajudou a levar os Estados Unidos à guerra, em abril de 1917.

**A cifra ADFGVX.** Usada pela Alemanha em 1918, combina as duas operações básicas:

1. cada letra ou algarismo é trocado por **duas** letras entre A, D, F, G, V e X, por meio de uma tabela $`6\times6`$;
2. o resultado passa por uma **transposição** de colunas, definida por uma palavra-chave.

A substituição divide cada símbolo em dois, e a transposição separa as metades. O francês Georges Painvin decifrou mensagens em junho de 1918, durante a ofensiva sobre Paris.

## 2. A cifra perfeita

Em 1917, Gilbert Vernam criou um aparelho que somava a mensagem a uma fita com a chave. Joseph Mauborgne percebeu o ponto decisivo: a chave deve ser **aleatória** e **nunca repetida**. É a **chave de uso único** (*one-time pad*).

As condições são três:

- a chave é sorteada, com todas as possibilidades igualmente prováveis;
- tem o tamanho da mensagem;
- é usada uma única vez e destruída.

### Teorema (Shannon, 1949)

*Com essas condições, o texto cifrado não dá nenhuma informação sobre a mensagem, além do seu tamanho.*

**Demonstração.** Fixe um texto cifrado $`c`$ de $`n`$ letras. Para **cada** mensagem $`m`$ de $`n`$ letras, existe exatamente uma chave que leva $`m`$ em $`c`$: $`k=c-m`$. Como as $`26^n`$ chaves são igualmente prováveis, a chance de observar $`c`$ é $`1/26^n`$, seja qual for $`m`$. Ver $`c`$ não torna nenhuma mensagem mais provável do que já era. $`\blacksquare`$

A força bruta não ajuda: ela produz **todas** as mensagens de $`n`$ letras, sem indicar a certa.

**O preço.** Shannon também provou que sigilo perfeito exige pelo menos tantas chaves quantas mensagens. É preciso distribuir, com segurança, uma chave tão longa quanto tudo o que se quer dizer. Por isso, a cifra foi reservada a casos especiais, como comunicações diplomáticas.

## 3. As máquinas: a Enigma

Patenteada por Arthur Scherbius em 1918, a Enigma foi adotada pelas forças alemãs. Ao teclar uma letra, a corrente passa pelo painel de cabos, por três rotores, por um refletor e volta. Uma lâmpada mostra a letra cifrada. A cada tecla, um rotor gira, e a substituição muda.

**Quantas configurações?** No modelo do exército usado na guerra:

- ordem de 3 rotores escolhidos entre 5: $`5\cdot4\cdot3=60`$;
- posição inicial dos rotores: $`26^3=17\,576`$;
- painel com 10 cabos: $`\dfrac{26!}{6!\,10!\,2^{10}}=150\,738\,274\,937\,250`$.

O produto é $`158\,962\,555\,217\,826\,360\,000\approx1{,}6\cdot10^{20}`$, cerca de 67 bits.

**A fraqueza.** Por causa do refletor, **nenhuma letra era cifrada como ela mesma**. Com uma palavra provável, eliminavam-se posições.

**Quem quebrou.** Marian Rejewski reconstruiu a máquina em 1932, com matemática e documentos obtidos pela espionagem francesa. Em 1939, os poloneses entregaram seus resultados a britânicos e franceses. Em Bletchley Park, Alan Turing e Gordon Welchman projetaram as *bombes*, que testavam configurações a partir de palavras prováveis. Procedimentos ruins dos operadores, como mensagens padronizadas, ajudaram muito.

O *Colossus*, um dos primeiros computadores eletrônicos, foi construído em 1943-1944 para atacar **outra** máquina, a Lorenz.

## 4. Bits e XOR

Com os computadores, a mensagem vira uma sequência de bits. A operação central é o **ou exclusivo** (XOR), $`\oplus`$: o resultado é 1 quando os bits são diferentes.

| $`a`$ | $`b`$ | $`a\oplus b`$ |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

É a soma módulo 2. Duas propriedades explicam seu uso: $`a\oplus a=0`$ e $`a\oplus0=a`$. Logo, $`(m\oplus k)\oplus k=m`$. **Cifrar e decifrar são a mesma operação.**

## 5. Cifras de bloco: DES e AES

Uma **cifra de bloco** transforma blocos de tamanho fixo, com uma chave, repetindo várias **rodadas** de substituição e permutação.

**DES** (*Data Encryption Standard*, 1977). Baseado em uma cifra da IBM, alterada após consulta à NSA. Blocos de 64 bits, chave de **56 bits** e 16 rodadas. A chave curta foi criticada desde o início. Em 1998, uma máquina da EFF, de menos de 250 mil dólares, encontrou uma chave em cerca de 56 horas. O padrão foi retirado em 2005.

**3DES.** Aplica o DES três vezes. Prolongou sua vida, mas também está em retirada: o NIST não admite seu uso para cifrar novos dados desde 2024.

**AES** (*Advanced Encryption Standard*, 2001). Escolhido em concurso público, é o algoritmo Rijndael, dos belgas Joan Daemen e Vincent Rijmen. Blocos de 128 bits, chaves de 128, 192 ou 256 bits, com 10, 12 ou 14 rodadas. É o padrão atual, e não se conhece ataque prático contra ele.

![Chaves e tempo de força bruta](figura-1.png)

**Modo de operação.** Cifrar cada bloco separadamente (modo ECB) é um erro: blocos iguais dão cifras iguais, e os padrões aparecem. Usam-se modos que variam a entrada e também autenticam, como o GCM.

## 6. Exemplos resolvidos

**Exemplo 1 (chave de uso único).** Cifre PAZ com a chave XMC (letras de 0 a 25).

P+X: $`15+23=38`$, resto 12 (M). A+M: 12 (M). Z+C: $`25+2=27`$, resto 1 (B). Resultado: MMB.

**Exemplo 2 (sigilo perfeito).** Mostre que MMB também pode ser SIM ou NAO.

Com a chave UEP, MMB vira SIM. Com ZMN, vira NAO. Quem não tem a chave não pode decidir.

**Exemplo 3 (XOR).** Cifre 1011001 com a chave 0110110.

Bit a bit: 1101111. Repetindo com a mesma chave, volta-se a 1011001.

**Exemplo 4 (chave repetida).** Duas mensagens são cifradas com a mesma chave: $`c_1=m_1\oplus k`$ e $`c_2=m_2\oplus k`$. O que o atacante descobre?

$`c_1\oplus c_2=m_1\oplus m_2`$. A chave desaparece, e sobra uma relação entre as mensagens. Palavras prováveis revelam as duas.

**Exemplo 5 (Enigma).** Um operador alemão transmitiu XWETTQRAB. A palavra provável é WETTER ("tempo"). Em que posições ela **não** pode estar?

Nenhuma letra pode coincidir com ela mesma. WETTER cabe a partir das posições 1 a 4:

- posição 1, contra XWETTQ: a 4ª letra é T nas duas. Impossível;
- posição 2, contra WETTQR: W coincide. Impossível;
- posição 3, contra ETTQRA: a 3ª letra é T nas duas. Impossível;
- posição 4, contra TTQRAB: nenhuma coincidência. Possível.

**Exemplo 6 (tempo do DES).** Uma máquina testa $`9\cdot10^{10}`$ chaves por segundo. Quanto tempo leva para percorrer as $`2^{56}`$ chaves?

$`2^{56}/(9\cdot10^{10})\approx8{,}0\cdot10^5`$ s, ou 9,3 dias. Em média, a chave aparece na metade desse tempo.

**Exemplo 7 (de 56 para 128 bits).** Com a mesma máquina, quantas vezes mais tempo exige o AES de 128 bits?

$`2^{128-56}=2^{72}\approx4{,}7\cdot10^{21}`$ vezes.

## 7. Erros comuns

- **Reutilizar a chave de uso único.** Ela deixa de ser perfeita imediatamente.
- **Gerar a "chave única" com um método previsível.** Precisa ser aleatória.
- **Creditar a quebra da Enigma só a Turing.** O trabalho polonês veio antes e foi essencial.
- **Dizer que o Colossus quebrou a Enigma.** Era para a máquina Lorenz.
- **Usar o DES hoje.**
- **Usar uma boa cifra de bloco em modo ECB.**

## 8. Resumo

- Chave de uso único: sigilo perfeito, com chave aleatória, do tamanho da mensagem e sem repetição.
- Enigma: cerca de $`10^{20}`$ configurações, vencida por falhas de projeto, de procedimento e por boa matemática.
- XOR cifra e decifra.
- DES tem 56 bits e está obsoleto. O AES é o padrão desde 2001.

## Questões

**Nível 1: conceitos**

1. Cite as três condições da chave de uso único.
2. Calcule $`110010\oplus011011`$.
3. Qual característica da Enigma ajudava a eliminar posições de uma palavra provável?

**Nível 2: aplicação**

4. Decifre $`c=100111`$ com a chave $`k=101010`$.
5. Um texto cifrado de 3 letras é FGH. Que chave o transforma em SOL?
6. Quantas ordens haveria para 3 rotores escolhidos entre 8? Quantas vezes mais que entre 5?
7. Interceptam-se $`c_1=1100`$ e $`c_2=0101`$, cifrados com a mesma chave. Descobre-se que $`m_1=1010`$. Ache $`m_2`$.

**Nível 3: raciocínio**

8. Prove que XOR é associativo e use isso para mostrar que cifrar com $`k_1`$ e depois com $`k_2`$ equivale a cifrar com uma única chave.
9. Uma cifra de sigilo perfeito tem $`M`$ mensagens possíveis e $`K`$ chaves. Mostre que $`K\ge M`$.
10. Duplicar o DES com duas chaves de 56 bits parece dar 112 bits. Descreva a ideia do ataque de encontro no meio, para quem tem um par (claro, cifrado), e estime o número de operações.

<details>
<summary><b>Gabarito comentado</b></summary>

1. Aleatória, do tamanho da mensagem e usada uma única vez (e mantida em segredo).
2. $`101001`$.
3. Nenhuma letra era cifrada como ela mesma.
4. $`100111\oplus101010=001101`$.
5. $`k=c-m`$: F−S $`=5-18=-13\to13`$ (N); G−O $`=6-14=-8\to18`$ (S); H−L $`=7-11=-4\to22`$ (W). Chave NSW.
6. $`8\cdot7\cdot6=336`$, ou 5,6 vezes 60.
7. $`k=c_1\oplus m_1=0110`$. $`m_2=0101\oplus0110=0011`$.
8. XOR é a soma módulo 2 bit a bit, e a soma é associativa. Então $`(m\oplus k_1)\oplus k_2=m\oplus(k_1\oplus k_2)`$, uma cifragem com a chave $`k_1\oplus k_2`$.
9. Fixe $`c`$ que possa ocorrer. Com sigilo perfeito, toda mensagem deve poder gerar $`c`$, com alguma chave. Mensagens diferentes exigem chaves diferentes, pois uma mesma chave decifra $`c`$ de um só modo. Logo há pelo menos $`M`$ chaves.
10. Cifra-se $`m`$ com todas as $`2^{56}`$ primeiras chaves e guardam-se os resultados. Decifra-se $`c`$ com todas as $`2^{56}`$ segundas chaves e procuram-se coincidências. São cerca de $`2\cdot2^{56}=2^{57}`$ operações, e não $`2^{112}`$, ao custo de muita memória.

</details>

## No computador

[`aula08.py`](aula08.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 7](../aula-07-idade-moderna) | [Início](../README.md) | [Aula 9](../aula-09-atualidade)
