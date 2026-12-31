# Aula 6 – Idade Média: cifras monoalfabéticas e análise de frequências

**Conteúdo:** cifra monoalfabética geral, alfabeto com palavra-chave, cifra afim, método da palavra provável, análise de frequências e contribuição árabe.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- construir uma cifra monoalfabética com palavra-chave e uma cifra afim;
- contar as chaves de cada tipo de cifra;
- aplicar a análise de frequências e a palavra provável;
- explicar por que um espaço de chaves enorme não garante segurança.

## 1. Cifras monoalfabéticas

Uma cifra é **monoalfabética** quando cada letra é trocada sempre pelo mesmo símbolo, e letras diferentes, por símbolos diferentes. Matematicamente, a chave é uma **permutação** do alfabeto. O número de chaves é

```math
26!=403\,291\,461\,126\,605\,635\,584\,000\,000\approx4{,}0\cdot10^{26},
```

cerca de $`2^{88}`$. A força bruta é inviável. César usa só 26 dessas permutações.

O problema prático é **memorizar** a chave. Escrita em um papel, ela pode ser capturada. Há duas saídas clássicas.

### Alfabeto com palavra-chave

Escolha uma palavra, elimine as letras repetidas e complete com as letras que faltam, em ordem. Com MONARQUIA:

```
claro:   A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
cifrado: M O N A R Q U I B C D E F G H J K L P S T V W X Y Z
```

Note que as últimas letras ficam no lugar. É uma fraqueza de palavras sem letras do fim do alfabeto.

### Cifra afim

Com as letras numeradas de 0 a 25,

```math
E(x)=(ax+b)\bmod26 .
```

A chave é o par $`(a,b)`$. Nem todo $`a`$ serve: com $`a=13`$, por exemplo, A e C vão para a mesma letra. É preciso $`\text{mdc}(a,26)=1`$ (veremos o motivo na Aula 16). Restam 12 valores: 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23 e 25. Com 26 valores de $`b`$, são $`12\cdot26=312`$ chaves.

Para decifrar, usa-se $`x=a^{-1}(y-b)\bmod26`$, em que $`a^{-1}`$ é o número tal que $`a\cdot a^{-1}`$ deixa resto 1 na divisão por 26. Por exemplo, $`5^{-1}=21`$, pois $`5\cdot21=105=4\cdot26+1`$.

## 2. A criptoanálise nasce

Durante séculos, as cifras monoalfabéticas pareceram seguras. Isso mudou no mundo árabe, em um período de grande desenvolvimento da matemática, da estatística e do estudo da língua. No século IX, **al-Kindi** descreveu, em um tratado sobre a decifração de mensagens, o método que derruba todas elas.

> **Análise de frequências.** Em um texto longo, cada letra aparece com uma frequência característica da língua. A cifra monoalfabética troca os nomes das letras, mas **não muda as frequências**.

Em português, as frequências aproximadas são:

| Letra | % | Letra | % | Letra | % | Letra | % |
|---|---|---|---|---|---|---|---|
| A | 14,6 | R | 6,5 | U | 4,6 | P | 2,5 |
| E | 12,6 | I | 6,2 | T | 4,3 | V | 1,7 |
| O | 10,7 | N | 5,1 | C | 3,9 | G | 1,3 |
| S | 7,8 | D | 5,0 | L | 2,8 | H | 1,3 |
| | | M | 4,7 | | | Q | 1,2 |

As demais (B, F, Z, J, X, K, W, Y) têm cerca de 1% ou menos. Os valores variam um pouco conforme os textos contados.

![Frequências de um texto claro e do mesmo texto cifrado](figura-1.png)

### O método, passo a passo

1. Conte as letras do texto cifrado.
2. Associe as mais comuns a A, E e O, como hipótese.
3. Procure pares e trincas frequentes: DE, QU, ES, RA, QUE, NTE.
4. Use letras dobradas: em português, só RR e SS são comuns.
5. Complete palavras, corrija e repita.

### Palavra provável

Se é provável que certa palavra esteja no texto (um nome, uma saudação), procura-se um trecho com o **mesmo padrão de repetições**. AMANHA tem padrão 1-2-1-3-4-1: a primeira, a terceira e a sexta letras são iguais. Só poucos trechos servem. O método é usado também para decifrar escritas antigas.

## 3. A lição

A força bruta mede o tamanho do espaço de chaves. A análise de frequências **não testa chaves**: explora a estrutura que a cifra deixa passar. Por isso, $`2^{88}`$ chaves não bastam aqui.

A Europa medieval usou pouco a criptografia, e a análise de frequências só se tornou comum por lá no Renascimento. As respostas a ela são o tema da próxima aula.

## 4. Exemplos resolvidos

**Exemplo 1 (palavra-chave).** Com o alfabeto de MONARQUIA, cifre OSOLNASCE.

O→H, S→P, O→H, L→E, N→G, A→M, S→P, C→N, E→R. Resultado: HPHEGMPNR.

**Exemplo 2 (cifra afim).** Cifre CIFRA com $`E(x)=(5x+8)\bmod26`$.

C: $`5\cdot2+8=18`$ (S). I: $`5\cdot8+8=48`$, resto 22 (W). F: $`33`$, resto 7 (H). R: $`93`$, resto 15 (P). A: 8 (I). Resultado: SWHPI.

**Exemplo 3 (decifrar a afim).** Decifre a letra S da cifra anterior.

$`x=21(18-8)=210`$, e $`210=8\cdot26+2`$. É a letra 2, C.

**Exemplo 4 (valor proibido de $`a`$).** Mostre que $`E(x)=(2x+1)\bmod26`$ não serve.

A: 1. N ($`x=13`$): $`27`$, resto 1. A e N viram a mesma letra, e não dá para decifrar.

**Exemplo 5 (duas letras quebram a afim).** Em um texto cifrado com uma cifra afim, supõe-se que A virou I e E virou C. Ache a chave.

De A: $`b=8`$. De E: $`4a+8`$ deixa resto 2, ou seja, $`4a`$ deixa resto $`2-8+26=20`$. Então $`a=5`$ ou $`a=18`$. Só 5 é permitido. A chave é $`(5,8)`$.

**Exemplo 6 (padrão).** Qual destes trechos pode ser AMANHA em uma cifra monoalfabética? (a) XQXRTX; (b) XQXRTQ; (c) XQXRXX.

(a). Em (b), a última letra deveria repetir a primeira. Em (c), a quinta não pode repetir.

**Exemplo 7 (contagem).** Um texto cifrado de 200 letras tem 30 letras K, 26 letras V e 21 letras T. Que hipótese é razoável?

$`15\%`$, $`13\%`$ e $`10{,}5\%`$: K, V e T devem ser A, E e O, nessa ordem. É uma hipótese, a ser testada com o contexto.

## 5. Erros comuns

- **Achar que muitas chaves garantem segurança.**
- **Tratar as frequências como exatas.** Em textos curtos, a ordem muda bastante.
- **Usar $`a`$ par ou múltiplo de 13 na cifra afim.**
- **Deixar letras repetidas na palavra-chave.** A substituição deixaria de ser única.
- **Manter espaços e pontuação no texto cifrado.** Palavras de uma letra (A, E, O) entregam muito.

## 6. Resumo

- Monoalfabética geral: $`26!`$ chaves. Afim: 312. César: 25 úteis.
- A substituição preserva as frequências, e isso basta para quebrá-la.
- A palavra provável usa o padrão de repetições.
- Al-Kindi (século IX) é o autor do registro mais antigo conhecido da análise de frequências.

## Questões

**Nível 1: conceitos**

1. Construa o alfabeto cifrado com a palavra-chave FRATERNIDADE.
2. Com ele, cifre LIBERDADE.
3. Por que a cifra de César é um caso particular da cifra afim?

**Nível 2: aplicação**

4. Cifre LETRA com $`E(x)=(7x+3)\bmod26`$.
5. Verifique que $`7^{-1}=15`$ módulo 26 e decifre a letra G da cifra da questão 4.
6. Em uma cifra afim, A virou D e B virou K. Ache a chave.
7. Dê o padrão de repetições de ATACAR e de BATATA. Eles podem corresponder ao mesmo trecho cifrado?

**Nível 3: raciocínio**

8. Prove que a composição de duas cifras afins é uma cifra afim.
9. Mostre que uma cifra monoalfabética aplicada duas vezes, com chaves diferentes, continua monoalfabética. O que isso diz sobre a análise de frequências?
10. O **índice de coincidência** de um texto é a probabilidade de duas letras sorteadas serem iguais. Se as frequências são $`p_1,\dots,p_{26}`$, ele é aproximadamente $`\sum p_i^2`$. Explique por que uma cifra monoalfabética não o altera. Qual é o valor para letras equiprováveis?

<details>
<summary><b>Gabarito comentado</b></summary>

1. Sem repetições: F R A T E N I D. Completo: FRATENIDBCGHJKLMOPQSUVWXYZ.
2. HBREPTFTE.
3. É a afim com $`a=1`$: $`E(x)=x+b`$.
4. CFGSD.
5. $`7\cdot15=105=4\cdot26+1`$. G é 6: $`15(6-3)=45`$, resto 19, que é T.
6. $`b=3`$ e $`a+3=10`$, então $`a=7`$. A chave é $`(7,3)`$.
7. ATACAR: 1-2-1-3-1-4. BATATA: 1-2-3-2-3-2. Os padrões são diferentes, então não.
8. $`a_2(a_1x+b_1)+b_2=(a_1a_2)x+(a_2b_1+b_2)`$. Como $`a_1`$ e $`a_2`$ não têm fator comum com 26, $`a_1a_2`$ também não tem.
9. A composição de duas permutações é uma permutação. Cada letra continua com um único substituto, e a análise de frequências funciona do mesmo modo.
10. A cifra só reordena os $`p_i`$, e a soma dos quadrados não depende da ordem. Para letras equiprováveis, $`26\cdot\left(\frac1{26}\right)^2=\frac1{26}\approx0{,}038`$. Em português, o valor fica perto de 0,078.

</details>

## No computador

[`aula06.py`](aula06.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 5](../aula-05-antiguidade) | [Início](../README.md) | [Aula 7](../aula-07-idade-moderna)
