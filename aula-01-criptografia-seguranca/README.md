# Aula 1 – Criptografia e segurança da informação

**Conteúdo:** conceitos de criptografia e esteganografia, substituição e transposição, chave e algoritmo, princípio de Kerckhoffs, espaço de chaves e força bruta.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- distinguir criptografia, esteganografia e codificação;
- usar corretamente os termos texto claro, texto cifrado, algoritmo e chave;
- explicar por que a segurança deve estar na chave, e não no segredo do método;
- estimar o tempo de um ataque de força bruta.

## 1. O problema

Alice quer enviar uma mensagem a Bob por um canal que outras pessoas podem observar: um mensageiro, o rádio, a internet. Ela quer que só Bob a entenda. Há duas ideias antigas para isso.

- **Esteganografia:** esconder a **existência** da mensagem. Vem do grego *steganós* (coberto) e *graphé* (escrita). Exemplos: tinta invisível, um texto reduzido a um ponto, dados escondidos nos bits menos importantes de uma imagem.
- **Criptografia:** esconder o **significado** da mensagem. Vem de *kryptós* (escondido) e *graphé*. Quem intercepta vê o texto, mas não o compreende.

Heródoto conta o caso de uma mensagem tatuada na cabeça raspada de um mensageiro, que viajou depois de o cabelo crescer. É esteganografia: se alguém descobrisse o truque, leria tudo. As duas técnicas podem ser combinadas.

**Codificação não é criptografia.** O código Morse, o ASCII e o Base64 são públicos e não têm chave. Servem para representar e transmitir dados, não para protegê-los.

## 2. Vocabulário

| Termo | Significado |
|---|---|
| Texto claro ($`m`$) | a mensagem original |
| Texto cifrado ($`c`$) | o resultado da cifragem |
| Algoritmo | o método de cifrar e decifrar |
| Chave ($`k`$) | a informação que escolhe uma transformação entre muitas |
| Criptoanálise | o estudo de como recuperar $`m`$ ou $`k`$ sem autorização |
| Criptologia | criptografia e criptoanálise juntas |

Escrevemos $`c=E_k(m)`$ para cifrar e $`m=D_k(c)`$ para decifrar. Todo sistema correto satisfaz

```math
D_k(E_k(m))=m\quad\text{para toda mensagem } m .
```

Quando a mesma chave cifra e decifra, o sistema é **simétrico**. Quando há um par de chaves, uma pública e outra privada, é **assimétrico** (Aulas 9 e 21).

## 3. As duas operações básicas

**Substituição.** Cada símbolo é trocado por outro, sem mudar de posição. Se cada letra vira a seguinte do alfabeto, CASA vira DBTB.

**Transposição.** Os símbolos são os mesmos, mas mudam de posição.

Cifras modernas repetem muitas vezes combinações dessas duas ideias. Shannon chamou os efeitos procurados de **confusão** (esconder a relação entre a chave e o texto cifrado) e **difusão** (espalhar a influência de cada símbolo da mensagem).

![Substituição, transposição e tempo de força bruta](figura-1.png)

## 4. O princípio de Kerckhoffs

> **Princípio de Kerckhoffs (1883).** Um sistema criptográfico deve continuar seguro mesmo que tudo sobre ele seja conhecido, exceto a chave.

As razões são práticas:

- um método é usado por muitas pessoas e acaba conhecido;
- trocar uma chave é fácil; trocar um método é caro;
- métodos públicos são examinados por muitos especialistas, e as falhas aparecem antes.

Confiar no segredo do método é a chamada **segurança por obscuridade**. Ela pode somar, mas não substitui uma boa cifra.

## 5. Espaço de chaves e força bruta

O **espaço de chaves** é o conjunto das chaves possíveis. No ataque de **força bruta**, testam-se todas. Se há $`N`$ chaves e se testam $`v`$ por segundo, o tempo máximo é $`N/v`$, e o tempo médio é cerca da metade.

Uma chave de $`b`$ bits tem $`2^b`$ valores. **Cada bit a mais dobra o trabalho.**

Um espaço grande é **necessário**, mas não **suficiente**. Veremos na Aula 6 uma cifra com mais de $`10^{26}`$ chaves que se quebra com papel e lápis.

## 6. Segurança da informação

A criptografia é uma parte da **segurança da informação**, que inclui também controle de acesso, cópias de segurança, atualização de programas e treinamento de pessoas. Uma **política de segurança** define o que proteger, de quem e com que esforço. Uma senha forte escrita em um papel colado no monitor mostra que a tecnologia sozinha não resolve.

**Um debate em aberto.** Em 1991, Phil Zimmermann distribuiu o PGP, programa que levou criptografia forte ao público, e foi investigado nos Estados Unidos por possível violação de regras de exportação. O caso foi encerrado em 1996, sem acusação. O debate continua. Quem defende criptografia forte para todos cita a privacidade, o sigilo profissional e a proteção contra crimes digitais. Quem defende algum acesso do Estado cita investigações de crimes graves. Um ponto técnico pesa na discussão: um mecanismo de acesso especial também pode ser descoberto e usado por terceiros.

## 7. Exemplos resolvidos

**Exemplo 1 (substituição).** Cifre ZEBRA trocando cada letra pela seguinte, com A depois de Z.

Z→A, E→F, B→C, R→S, A→B. Resultado: AFCSB.

**Exemplo 2 (transposição).** Escreva CRIPTOGRAFIA em duas linhas, alternando as letras, e leia uma linha após a outra.

Linha 1: C I T G A I. Linha 2: R P O R F A. Resultado: CITGAIRPORFA. As letras são as mesmas, em outra ordem.

**Exemplo 3 (classificar).** Diga se é criptografia, esteganografia ou codificação: (a) uma mensagem em tinta invisível; (b) um arquivo protegido por senha com o algoritmo AES; (c) um texto em Base64.

(a) Esteganografia. (b) Criptografia. (c) Codificação: qualquer pessoa desfaz, sem chave.

**Exemplo 4 (esconder bits).** Esconda os bits 1, 0 e 1 no último bit dos números 200, 201 e 150, que representam cores.

O último bit é a paridade. Os números viram 201 (ímpar), 200 (par) e 151 (ímpar). A cor muda menos do que o olho percebe.

**Exemplo 5 (força bruta em 56 bits).** Um computador testa $`10^9`$ chaves por segundo. Quanto tempo leva, no máximo, para testar todas as chaves de 56 bits?

$`2^{56}\approx7{,}2\cdot10^{16}`$ chaves. O tempo é de cerca de $`7{,}2\cdot10^{7}`$ s, ou 834 dias. Com mil máquinas, menos de um dia.

**Exemplo 6 (128 bits).** E 128 bits, com $`10^{12}`$ chaves por segundo?

$`2^{128}\approx3{,}4\cdot10^{38}`$. O tempo passa de $`10^{19}`$ anos. A idade do universo é de cerca de $`1{,}4\cdot10^{10}`$ anos.

**Exemplo 7 (bits a mais).** Quantas vezes aumenta o trabalho ao passar de 56 para 64 bits?

$`2^{64}/2^{56}=2^8=256`$ vezes.

## 8. Erros comuns

- **Confundir esconder a mensagem com esconder o significado.**
- **Tratar Base64 ou Morse como proteção.**
- **Achar que manter o algoritmo em segredo basta.**
- **Pensar que dobrar o número de bits dobra o trabalho.** Ele fica ao quadrado: de $`2^{64}`$ para $`2^{128}`$.
- **Concluir que uma cifra é segura só porque tem muitas chaves.**

## 9. Resumo

- Criptografia esconde o significado; esteganografia esconde a existência.
- Cifrar é aplicar um algoritmo público com uma chave secreta.
- Substituição troca símbolos; transposição troca posições.
- Uma chave de $`b`$ bits tem $`2^b`$ valores, e cada bit dobra o trabalho de força bruta.

## Questões

**Nível 1: conceitos**

1. Classifique em criptografia, esteganografia ou codificação: (a) código Morse; (b) mensagem escondida no áudio de uma música; (c) texto com as letras trocadas segundo uma tabela secreta.
2. Decifre FTDPMB, em que cada letra foi trocada pela seguinte do alfabeto.
3. Um serviço secreto cifra uma mensagem e a leva em uma cápsula sob a pele do portador. Que técnicas foram usadas? Qual é a vantagem de combiná-las?

**Nível 2: aplicação**

4. Cifre SEGURANCA com o método das duas linhas do Exemplo 2.
5. Quantas chaves tem uma cifra de 40 bits? Quanto tempo leva para testar todas a $`10^6`$ chaves por segundo?
6. Uma cifra leva 1 hora para ser quebrada por força bruta. Quantos bits devem ser acrescentados à chave para que leve pelo menos 100 anos (use 1 ano = 8766 h)?
7. Uma empresa afirma: "nosso algoritmo é secreto, por isso é inquebrável". Critique a frase.

**Nível 3: raciocínio**

8. Uma transposição embaralha uma mensagem de 10 letras distintas. Quantas ordens são possíveis? Quantos bits teria uma chave que escolhesse qualquer uma delas?
9. Explique por que a contagem de letras do texto cifrado permite distinguir uma transposição de uma substituição.
10. Prove que, em um sistema correto, para uma chave fixa $`k`$, duas mensagens diferentes nunca têm o mesmo texto cifrado.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Codificação. (b) Esteganografia. (c) Criptografia, por substituição.
2. ESCOLA.
3. Criptografia e esteganografia. Se a cápsula for encontrada, o conteúdo continua protegido pela cifra.
4. Linha 1: S G R N A. Linha 2: E U A C. Resultado: SGRNAEUAC.
5. $`2^{40}=1\,099\,511\,627\,776`$ chaves. O tempo é de $`1{,}1\cdot10^6`$ s, cerca de 12,7 dias.
6. São necessárias $`100\cdot8766=876\,600`$ horas. Como $`2^{19}=524\,288`$ e $`2^{20}=1\,048\,576`$, bastam 20 bits.
7. Contraria o princípio de Kerckhoffs. O método pode vazar ou ser deduzido do programa, e sem exame público as falhas demoram a aparecer. A segurança deve depender só da chave.
8. $`10!=3\,628\,800`$. Como $`2^{21}<10!<2^{22}`$, são 22 bits.
9. Na transposição, cada letra aparece o mesmo número de vezes que no texto claro, e a letra A continua sendo a mais comum em português. Na substituição, as contagens passam para outros símbolos.
10. Se $`E_k(m_1)=E_k(m_2)`$, aplicando $`D_k`$ aos dois lados, $`m_1=D_k(E_k(m_1))=D_k(E_k(m_2))=m_2`$. Logo $`E_k`$ é injetiva.

</details>

## No computador

[`aula01.py`](aula01.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Início](../README.md) | [Aula 2](../aula-02-ataques)
