# Aula 4 – Modelo de segurança em rede

**Conteúdo:** modelo de comunicação segura, tarefas de projeto, terceiro de confiança, distribuição de chaves, intermediário malicioso, defesa em camadas e gestão de risco.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- identificar os elementos de um modelo de comunicação segura;
- listar as tarefas para projetar um serviço de segurança;
- calcular quantas chaves são necessárias em um grupo;
- explicar o ataque do intermediário e o papel do terceiro de confiança;
- descrever, em linhas gerais, uma conexão HTTPS.

## 1. O que é um sistema seguro?

Um computador desligado e trancado é seguro, e inútil. Uma definição prática: um sistema é seguro quando

- faz **tudo** o que foi projetado para fazer;
- não faz **nada** além disso, mesmo que alguém tente forçá-lo.

Duas observações orientam o resto do curso.

**A luta é desigual.** Quem defende precisa fechar todas as entradas. Quem ataca precisa de uma só.

**Segurança não se demonstra por ausência de ataques.** Pode-se provar que um sistema foi invadido. Não se pode provar, só observando, que nunca foi.

Por isso, segurança é **gestão de risco**: reduzir a chance e o dano a um nível aceitável, com um custo razoável.

## 2. O modelo

![Modelo de comunicação segura](figura-1.png)

Os elementos são:

- os **principais**, que querem se comunicar (Alice e Bob);
- o **canal**, por onde passa a informação, acessível ao adversário;
- a **transformação** aplicada à mensagem (cifrar, autenticar);
- a **informação secreta** (as chaves), desconhecida do adversário;
- às vezes, um **terceiro de confiança**, que distribui chaves ou atesta identidades.

Supõe-se o pior: o adversário lê, altera, apaga e insere mensagens no canal, e conhece os algoritmos.

## 3. As quatro tarefas de projeto

1. **Escolher o algoritmo** da transformação. Na prática, usar um padrão público e consagrado, sem inventar um próprio.
2. **Gerar a chave** com aleatoriedade de boa qualidade.
3. **Distribuir a chave** sem que o adversário a obtenha.
4. **Definir o protocolo:** a sequência de mensagens que os principais trocam para usar o algoritmo e a chave.

A maioria das falhas reais está nas tarefas 2, 3 e 4, e não no algoritmo.

## 4. Quantas chaves?

Em um grupo de $`n`$ pessoas em que cada par quer conversar em segredo com **chaves simétricas**, é preciso uma chave por par:

```math
\binom n2=\frac{n(n-1)}2 .
```

Cada pessoa guarda $`n-1`$ chaves. Com um **centro de distribuição**, cada um compartilha uma só chave de longo prazo com o centro, que gera chaves de sessão. São $`n`$ chaves, mas o centro vira um ponto único de falha e precisa ser confiável.

Com **chave pública**, cada pessoa tem um par. São $`n`$ pares, ou $`2n`$ chaves, e as públicas não precisam ser secretas.

## 5. O intermediário malicioso

Chave pública não precisa de sigilo, mas precisa de **autenticidade**. Suponha que Alice peça a chave pública de Bob e que Eva controle o canal:

1. Eva intercepta e envia a **sua** chave pública, dizendo que é a de Bob.
2. Alice cifra com a chave de Eva.
3. Eva lê, cifra de novo com a chave verdadeira de Bob e repassa.

Ninguém percebe. É o ataque do **intermediário** (*man-in-the-middle*). A saída é o **certificado digital**: um terceiro de confiança, a **autoridade certificadora**, assina a frase "esta chave pertence a Bob".

## 6. Um caso real: HTTPS

Quando o navegador abre um endereço `https://`, o protocolo TLS faz, em linhas gerais:

1. o navegador e o servidor combinam os algoritmos;
2. trocam valores públicos e chegam a um segredo comum (Aula 22);
3. o servidor apresenta o certificado e prova, com uma assinatura, que tem a chave privada correspondente;
4. o restante da conversa é cifrado e autenticado com uma chave simétrica de sessão.

O antecessor do TLS, o SSL, está obsoleto, embora o nome ainda apareça.

**O que o cadeado garante:** a conversa é protegida e o servidor é o dono **daquele endereço**. **O que não garante:** que a loja é honesta. Um site falso, com endereço parecido, também pode ter cadeado.

## 7. Defesa em camadas

Nenhuma barreira é perfeita. Se um ataque precisa vencer $`n`$ barreiras **independentes**, com probabilidades $`p_1,\dots,p_n`$ de passar por cada uma, passa por todas com probabilidade $`p_1p_2\cdots p_n`$.

A independência é a parte difícil. Duas proteções do mesmo fabricante, com a mesma falha, valem por uma.

## 8. Exemplos resolvidos

**Exemplo 1 (chaves simétricas).** Quantas chaves são necessárias para 10, 100 e 1000 pessoas?

$`45`$, $`4\,950`$ e $`499\,500`$. Multiplicar as pessoas por 10 multiplica as chaves por cerca de 100.

**Exemplo 2 (comparar).** Para 100 pessoas, compare chaves simétricas par a par, um centro de distribuição e chave pública.

$`4\,950`$ chaves; $`100`$ chaves; $`200`$ chaves (100 pares), das quais só 100 são secretas.

**Exemplo 3 (o grupo cresce).** Quantas chaves novas são necessárias quando entra uma pessoa em um grupo de 50?

Uma para cada um dos 50. Confira: $`\binom{51}2-\binom{50}2=1275-1225=50`$.

**Exemplo 4 (e-mail comum).** Que serviços o e-mail sem proteção adicional oferece?

Há controle de acesso à caixa postal, por senha. Entre servidores, a transmissão costuma ser cifrada, mas os próprios servidores leem o conteúdo. A autenticidade do remetente é fraca, e não há não repúdio. Cifrar e assinar de ponta a ponta resolve boa parte.

**Exemplo 5 (camadas).** Um e-mail falso passa pelo filtro com probabilidade 0,05, engana o usuário com 0,10 e escapa da verificação em duas etapas com 0,02. Qual é a chance de sucesso, supondo independência?

$`0{,}05\cdot0{,}10\cdot0{,}02=0{,}0001`$, ou 1 em 10.000.

**Exemplo 6 (muitas tentativas).** No Exemplo 5, a empresa recebe 5.000 e-mails desses. Qual é a chance de pelo menos um dar certo?

$`1-0{,}9999^{5000}\approx0{,}393`$. Um risco pequeno por tentativa vira grande quando se repete.

**Exemplo 7 (qual tarefa falhou?).** Um sistema usa AES com 128 bits, mas a chave é gerada a partir do horário, em segundos, dentro de um dia conhecido. Quantas chaves o atacante testa?

$`86\,400`$, menos que $`2^{17}`$. O algoritmo é ótimo. A falha está na geração da chave.

## 9. Erros comuns

- **Inventar o próprio algoritmo.**
- **Achar que chave pública dispensa verificação.** Sem autenticidade, há o ataque do intermediário.
- **Confiar no cadeado como atestado de honestidade.**
- **Multiplicar probabilidades de barreiras que não são independentes.**
- **Cuidar do algoritmo e esquecer a geração e a guarda das chaves.**

## 10. Resumo

- Modelo: principais, canal, transformação, segredo e, às vezes, um terceiro de confiança.
- Quatro tarefas: algoritmo, geração, distribuição e protocolo.
- $`n`$ pessoas: $`\frac{n(n-1)}2`$ chaves simétricas par a par, ou $`n`$ pares de chaves públicas.
- Certificados defendem do intermediário.
- Segurança é gestão de risco, em camadas.

## Questões

**Nível 1: conceitos**

1. Identifique, em uma compra pela internet, os principais, o canal, o segredo e o terceiro de confiança.
2. Por que se diz que quem defende está em desvantagem?
3. Verdadeiro ou falso: (a) chaves públicas devem ser mantidas em segredo; (b) um site com HTTPS pode ser fraudulento; (c) com um centro de distribuição, o centro pode ler as conversas.

**Nível 2: aplicação**

4. Quantas chaves simétricas são necessárias para 25 pessoas, par a par? Quantas cada uma guarda?
5. Uma rede par a par usa 780 chaves. Quantas pessoas há?
6. Um ataque precisa vencer quatro barreiras independentes, cada uma com 20% de chance de falhar. Qual é a chance de sucesso?
7. Uma chave de 128 bits é gerada a partir de um PIN de 4 dígitos. Qual é o espaço de chaves real? A quantos bits equivale?

**Nível 3: raciocínio**

8. Descreva, passo a passo, o ataque do intermediário quando Alice **e** Bob trocam chaves públicas por um canal controlado por Eva. Quantos pares de chaves Eva usa?
9. No Exemplo 6, quantos e-mails tornam o sucesso mais provável que o fracasso?
10. Duas barreiras têm, cada uma, 10% de chance de falhar. Se são independentes, a chance de ambas falharem é 1%. Qual é a maior chance possível se não forem independentes? O que isso ensina?

<details>
<summary><b>Gabarito comentado</b></summary>

1. Principais: o comprador (navegador) e a loja (servidor). Canal: a internet. Segredo: a chave de sessão e a chave privada da loja. Terceiro: a autoridade certificadora.
2. Precisa proteger todos os pontos o tempo todo. Ao atacante basta uma falha, uma vez.
3. (a) Falso: a privada é que é secreta. (b) Verdadeiro. (c) Verdadeiro: ele gera as chaves de sessão.
4. $`\binom{25}2=300`$. Cada uma guarda 24.
5. $`n(n-1)=1560=40\cdot39`$, então 40 pessoas.
6. $`0{,}2^4=0{,}0016`$, ou 0,16%.
7. $`10^4=10\,000`$ chaves, cerca de 13,3 bits. O tamanho da chave não cria aleatoriedade que não existe na origem.
8. Alice envia sua chave; Eva a guarda e manda a Bob uma chave dela, como se fosse de Alice. Faz o mesmo no sentido contrário. Alice cifra para "Bob" com a chave de Eva; Eva decifra, lê, cifra com a chave verdadeira de Bob e envia. Eva pode usar dois pares, um para cada lado, ou o mesmo nos dois.
9. $`1-0{,}9999^n>0{,}5`$ dá $`n>\ln0{,}5/\ln0{,}9999\approx6931{,}1`$, ou seja, 6.932 e-mails.
10. 10%, quando sempre falham juntas. Camadas só somam proteção se tiverem causas de falha diferentes.

</details>

## No computador

[`aula04.py`](aula04.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 3](../aula-03-servicos-seguranca) | [Início](../README.md) | [Aula 5](../aula-05-antiguidade)
