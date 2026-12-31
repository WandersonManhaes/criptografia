# Aula 7 – Idade Moderna: cifras homofônicas e de Vigenère

**Conteúdo:** cifras homofônicas, disco de Alberti, cifra de Vigenère, exame de Kasiski, índice de coincidência e o impacto do telégrafo e do rádio.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- explicar como as cifras homofônicas tentam esconder as frequências;
- cifrar e decifrar com a cifra de Vigenère;
- estimar o tamanho da chave pelo exame de Kasiski e pelo índice de coincidência;
- descrever como se quebra uma cifra polialfabética.

## 1. A Europa contra a análise de frequências

A partir do século XV, cidades e reinos europeus criaram escritórios de cifras, as "câmaras negras". Em Veneza, Giovanni Soro ficou famoso no início do século XVI. Na França, o matemático François Viète decifrou mensagens de Filipe II da Espanha, que, incrédulo, queixou-se ao papa.

O caso mais dramático foi o de **Maria, rainha da Escócia**. Presa na Inglaterra, trocava cartas cifradas com conspiradores. Thomas Phelippes, a serviço de Elizabeth I, quebrou a cifra. As cartas serviram de prova, e Maria foi executada em fevereiro de 1587.

## 2. Cifras homofônicas

Se a letra A aparece em 14% do texto, pode-se dar a ela **vários símbolos** e alterná-los. Uma cifra é **homofônica** quando cada letra tem um conjunto de substitutos, em número proporcional à sua frequência. Assim, cada símbolo aparece mais ou menos o mesmo número de vezes.

Um exemplo com números de 00 a 99: A ganha 14 ou 15 números, E ganha 12 ou 13, Z ganha 1.

A proteção é parcial. As contagens de letras ficam niveladas, mas **pares** de letras continuam com padrões: Q é quase sempre seguido de U. A **Grande Cifra** de Luís XIV, dos Rossignol, usava centenas de números, a maioria para sílabas. Resistiu por cerca de dois séculos, até ser decifrada por Étienne Bazeries, na década de 1890.

## 3. Cifras polialfabéticas

A ideia nova é **trocar de alfabeto durante a mensagem**. A mesma letra passa a ter substitutos diferentes, conforme a posição.

- **Leon Battista Alberti** (c. 1467) descreve um disco com dois alfabetos, que se gira de tempos em tempos.
- **Johannes Trithemius** (1508) apresenta a tabela com os 26 alfabetos de César.
- **Giovan Battista Bellaso** (1553) usa uma palavra-chave para escolher o alfabeto.
- **Blaise de Vigenère** publica em 1586 um tratado com uma variante mais forte.

A cifra de Bellaso acabou conhecida, por engano, como **cifra de Vigenère**.

### A cifra de Vigenère

Repita a palavra-chave sob a mensagem e some as letras, módulo 26:

```math
c_i=(m_i+k_{i\bmod n})\bmod26,\qquad m_i=(c_i-k_{i\bmod n})\bmod26,
```

em que $`n`$ é o tamanho da chave. É uma sequência de $`n`$ cifras de César, uma para cada posição da chave.

```
claro:   C I F R A D E V I G E N E R E
chave:   C H A V E C H A V E C H A V E
cifrado: E P F M E F L V D K G U E M I
```

Com uma chave de $`n`$ letras há $`26^n`$ chaves. A letra E, que aparece 4 vezes no texto claro, virou L, G, E e I.

Por séculos, foi chamada de *le chiffre indéchiffrable*, a cifra indecifrável. Foi pouco usada, porque é lenta à mão e sujeita a erros.

## 4. Como ela cai

Tudo se resume a descobrir o tamanho $`n`$ da chave. Conhecido $`n`$, separam-se as letras em $`n`$ grupos: as letras de posições $`1`$, $`n+1`$, $`2n+1`$, ... formam o primeiro, e assim por diante. Cada grupo é uma **cifra de César**, que se quebra por frequências.

### Exame de Kasiski

Charles Babbage percebeu a falha por volta de 1854, sem publicá-la. Friedrich Kasiski a publicou em 1863.

Se um trecho repetido do texto claro cai na mesma posição da chave, o texto cifrado **também se repete**. A distância entre as repetições é múltiplo de $`n`$. Reunindo várias distâncias, $`n`$ deve dividir o seu máximo divisor comum. Algumas repetições são casuais, então se procura o fator que explica a maioria.

### Índice de coincidência

O índice de coincidência (Aula 6) vale cerca de 0,078 em português e 0,038 para letras ao acaso. No texto cifrado inteiro, ele fica baixo, porque há vários alfabetos misturados. Quando se separa o texto com o $`n`$ **correto**, cada grupo volta a ter índice alto. William Friedman introduziu essa medida no início dos anos 1920.

![Índice de coincidência médio por tamanho suposto da chave](figura-1.png)

A figura usa um texto de 600 letras cifrado com uma chave de 5 letras. Há picos em 5 e em seus múltiplos.

## 5. O telégrafo e o rádio

Em 1844, Samuel Morse inaugurou a primeira linha de telégrafo dos Estados Unidos. A mensagem passava pelas mãos do operador, e o comércio e o público passaram a usar cifras e códigos. Em meados da década de 1890, Guglielmo Marconi começou a transmitir por ondas de rádio. A partir daí, **qualquer um com um receptor** podia interceptar. O século XX começou com muita comunicação aberta e sem uma cifra confiável.

## 6. Exemplos resolvidos

**Exemplo 1 (cifrar).** Cifre ATAQUEAOAMANHECER com a chave SOL.

A chave repetida é SOLSOLSOLSOLSOLSO, com deslocamentos 18, 14 e 11. A+18=S, T+14=H, A+11=L, Q+18=I, ... Resultado: SHLIIPSCLEOYZSNWF.

**Exemplo 2 (decifrar).** Decifre EPFMEFLVDKGUEMI com a chave CHAVE.

E−2=C, P−7=I, F−0=F, M−21=R, E−4=A, ... Resultado: CIFRADEVIGENERE.

**Exemplo 3 (mesma letra, cifras diferentes).** No Exemplo 1, em que letras se transforma o A de ATAQUE AO AMANHECER?

As posições dos A são 1, 3, 7, 9 e 11. Os deslocamentos são S, L, S, L e O. O A vira S, L, S, L e O.

**Exemplo 4 (Kasiski).** Cifre ASAULASDEMATEMATICAEASAULASDEFISICA com SOL e ache as repetições.

O resultado é SGLMZLKRPEOEWALLWNSSLKOFDODVSQAGTUO. O trecho ASAULASDE aparece nas posições 1 e 21 do texto claro. A distância é 20, que **não** é múltiplo de 3. As cifras são diferentes: SGLMZLKRP e LKOFDODVS. Kasiski só enxerga repetições quando a distância é múltiplo do tamanho da chave.

**Exemplo 5 (mdc das distâncias).** Em um texto cifrado, há repetições a distâncias 30, 45, 75 e 105. Que tamanhos de chave são prováveis?

$`\text{mdc}(30,45,75,105)=15`$. Os candidatos são 3, 5 e 15 (1 seria César).

**Exemplo 6 (chave a partir de um trecho conhecido).** Sabe-se que o texto cifrado EPFME corresponde a CIFRA. Ache a chave.

Subtrai-se: E−C=2 (C), P−I=7 (H), F−F=0 (A), M−R=−5→21 (V), E−A=4 (E). A chave é CHAVE. Um trecho conhecido do tamanho da chave entrega tudo.

**Exemplo 7 (homofônica).** Com 100 símbolos, quantos dar às letras A (14,6%), E (12,6%) e Z (0,5%)?

15, 13 e 1. Nenhuma letra pode ficar sem símbolo.

## 7. Erros comuns

- **Pular a chave nos espaços.** A chave avança só com as letras cifradas.
- **Subtrair na hora de cifrar.**
- **Tomar qualquer divisor das distâncias como tamanho da chave.** O valor precisa explicar a maioria das repetições e ser confirmado pelo índice de coincidência.
- **Contar frequências no texto inteiro.** É preciso separar os $`n`$ grupos antes.
- **Achar que $`26^n`$ chaves garantem segurança.** O ataque trata uma letra da chave por vez: cerca de $`26n`$ testes.

## 8. Resumo

- Homofônica: vários símbolos por letra.
- Vigenère: vários alfabetos, escolhidos por uma palavra-chave.
- Kasiski e índice de coincidência revelam o tamanho da chave.
- Depois disso, restam $`n`$ cifras de César.

## Questões

**Nível 1: conceitos**

1. Qual é a diferença entre uma cifra homofônica e uma polialfabética?
2. O que acontece com a cifra de Vigenère se a chave tem uma só letra? E se for A?
3. Quantas chaves de 5 letras existem? Quantos testes bastam depois de conhecido o tamanho?

**Nível 2: aplicação**

4. Cifre ENCONTRODEMADRUGADA com a chave LUA.
5. As repetições de um texto cifrado têm distâncias 24, 36, 60 e 41. Qual é o tamanho provável da chave? O que dizer da distância 41?
6. O texto claro começa com SENHOR, e o cifrado, com UMNCOT. Ache a chave.
7. Uma mensagem de 300 letras é cifrada com chave de 6 letras. Quantas letras tem cada grupo para a análise de frequências? E se a chave tiver 100 letras?

**Nível 3: raciocínio**

8. Prove que, se um trecho se repete no texto claro a uma distância múltiplo de $`n`$, o trecho cifrado também se repete.
9. Uma mensagem é cifrada com a chave de tamanho 4 e, depois, com outra de tamanho 6. Mostre que o resultado é uma cifra de Vigenère e dê um tamanho de chave que serve.
10. Se a chave é tão longa quanto a mensagem, mas é um trecho de um livro conhecido, a cifra é segura? Compare com uma chave sorteada.

<details>
<summary><b>Gabarito comentado</b></summary>

1. Na homofônica, cada letra tem vários símbolos, mas cada símbolo representa sempre a mesma letra. Na polialfabética, o mesmo símbolo pode representar letras diferentes, conforme a posição.
2. Vira uma cifra de César. Com A, o deslocamento é zero, e nada muda.
3. $`26^5=11\,881\,376`$. Com o tamanho conhecido, $`5\cdot26=130`$ testes, um grupo por vez.
4. PHCZHTCIDPGAOLURUDL.
5. $`\text{mdc}(24,36,60)=12`$. O tamanho provável é 12 ou um divisor, como 3, 4 ou 6. A distância 41 é, provavelmente, uma coincidência.
6. U−S=2 (C), M−E=8 (I), N−N=0 (A), C−H=−5→21 (V), O−O=0 (A), T−R=2 (C). A chave é CIAVA, se repetida: o C volta na sexta posição, o que indica tamanho 5.
7. 50 letras, o que costuma bastar para uma boa hipótese. Com 100 letras de chave, são 3 por grupo, e a contagem não ajuda.
8. Se a distância é $`tn`$, as letras correspondentes estão nas posições $`i`$ e $`i+tn`$, que têm o mesmo resto na divisão por $`n`$. Usam a mesma letra da chave. Como as letras claras são iguais, as cifradas também são.
9. A posição $`i`$ recebe o deslocamento $`k_{i\bmod4}+l_{i\bmod6}`$, que se repete quando $`i`$ aumenta de $`\text{mmc}(4,6)=12`$. É uma Vigenère com chave de tamanho 12.
10. Não é segura: o texto do livro também tem frequências e palavras prováveis, e testar trechos comuns revela pedaços dos dois. Com chave sorteada, usada uma única vez, a cifra é inquebrável (Aula 8).

</details>

## No computador

[`aula07.py`](aula07.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 6](../aula-06-idade-media) | [Início](../README.md) | [Aula 8](../aula-08-seculo-xx)
