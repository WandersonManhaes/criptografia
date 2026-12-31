# Aula 3 – Serviços de segurança

**Conteúdo:** confidencialidade, integridade, autenticidade, não repúdio, controle de acesso e disponibilidade; funções hash, códigos de autenticação e detecção de erros.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- explicar os seis serviços de segurança e reconhecer qual falta em uma situação;
- associar cada serviço aos mecanismos que o realizam;
- distinguir erro acidental de alteração maliciosa;
- usar as ideias de função hash e de código de autenticação;
- calcular a disponibilidade de um sistema.

## 1. Os seis serviços

| Serviço | Pergunta que responde | Mecanismos típicos |
|---|---|---|
| Confidencialidade | quem pode ler? | cifras |
| Integridade | foi alterada? | hash, código de autenticação, assinatura |
| Autenticidade | quem enviou? | senha, código de autenticação, assinatura, certificado |
| Não repúdio | o autor pode negar? | assinatura digital, registro de data |
| Controle de acesso | quem pode fazer o quê? | permissões, perfis |
| Disponibilidade | está acessível quando preciso? | redundância, cópias, filtros |

Os três primeiros costumam aparecer juntos: ler, confiar no conteúdo e confiar na origem. **Cifrar garante só o primeiro.**

## 2. Confidencialidade

Protege o conteúdo, em trânsito ou armazenado. Proteger também o **tráfego** é mais difícil: exige esconder origem, destino, horário e volume.

## 3. Integridade

É preciso separar dois casos.

**Alteração acidental** (ruído, falha de disco). Bastam códigos de detecção de erros, como dígitos verificadores. Eles são públicos e fáceis de recalcular.

**Alteração maliciosa.** O atacante muda o conteúdo **e recalcula** o dígito. É preciso algo que ele não consiga refazer.

### Função hash criptográfica

Uma função **hash** recebe uma mensagem de qualquer tamanho e devolve um **resumo** de tamanho fixo. A SHA-256, por exemplo, devolve 256 bits. Exige-se que seja inviável:

- achar uma mensagem com um resumo dado (**resistência à pré-imagem**);
- dada uma mensagem, achar outra com o mesmo resumo (**segunda pré-imagem**);
- achar duas mensagens quaisquer com o mesmo resumo (**resistência a colisões**).

Colisões **existem**: há infinitas mensagens e um número finito de resumos. O que se pede é que ninguém consiga encontrá-las na prática.

Mudar uma letra muda, em média, metade dos bits do resumo. É o **efeito avalanche**.

![Efeito avalanche na SHA-256](figura-1.png)

**Hash não tem chave.** Quem altera a mensagem pode recalcular o resumo. Por isso, o resumo só protege se for obtido por um caminho confiável.

### Código de autenticação (MAC)

Um **MAC** é um resumo calculado com uma **chave secreta** compartilhada. Sem a chave, não se recalcula. O HMAC, construído sobre uma função hash, é o exemplo mais comum. Ele garante integridade e autenticidade **entre quem tem a chave**.

## 4. Autenticidade

Verificar a identidade de alguém usa três tipos de prova, os **fatores**:

- algo que a pessoa **sabe** (senha);
- algo que a pessoa **tem** (celular, cartão, chave física);
- algo que a pessoa **é** (impressão digital, rosto).

Dois fatores são de **tipos diferentes**. Senha mais PIN são dois segredos do mesmo tipo e não contam como dois fatores.

**Repetição.** Uma mensagem autêntica pode ser reenviada. Para evitar, inclui-se um valor que muda: data e hora, contador ou um número usado uma só vez (***nonce***).

## 5. Não repúdio

Impede que o autor negue o que enviou, ou que o destinatário negue o recebimento. O MAC **não** basta: como os dois têm a mesma chave, qualquer um deles poderia ter gerado o código. É preciso a **assinatura digital**, em que só o autor tem a chave privada (Aulas 9 e 21).

No Brasil, a Medida Provisória nº 2.200-2/2001 criou a ICP-Brasil, a infraestrutura de chaves públicas que dá validade jurídica a documentos assinados digitalmente.

## 6. Controle de acesso e disponibilidade

**Controle de acesso** vem depois da autenticação: primeiro se sabe quem é, depois o que pode. A regra do **menor privilégio** diz que cada um deve ter só as permissões de que precisa.

**Disponibilidade** $`A`$ é a fração do tempo em que o serviço funciona. Para componentes independentes:

- em **série** (todos precisam funcionar): $`A=A_1A_2\cdots A_n`$;
- em **paralelo** (basta um): $`A=1-(1-A_1)(1-A_2)\cdots(1-A_n)`$.

## 7. Exemplos resolvidos

**Exemplo 1 (que serviço falhou?).** (a) Um cliente diz que não fez uma compra feita por ele. (b) Um boleto chega com o código de barras trocado. (c) O sistema de matrícula sai do ar no último dia.

(a) Não repúdio. (b) Integridade (e autenticidade, se o emissor é falso). (c) Disponibilidade.

**Exemplo 2 (dígito verificador).** No código de barras de 13 dígitos, multiplicam-se os 12 primeiros por 1, 3, 1, 3, ... O último dígito completa a soma até um múltiplo de 10. Calcule-o para 978030640615.

$`9+3\cdot7+8+3\cdot0+3+3\cdot0+6+3\cdot4+0+3\cdot6+1+3\cdot5=93`$. Faltam 7 para 100. O dígito é 7.

Ele detecta qualquer erro em **um** dígito, mas não um falsificador, que refaz a conta.

**Exemplo 3 (hash).** Calculam-se os resumos SHA-256 de "Pague 100 reais" e "Pague 900 reais". Só um caractere muda. Quantos dos 256 bits mudam?

O código desta aula conta 126 bits diferentes, perto da metade.

**Exemplo 4 (hash ou MAC?).** Um arquivo e o seu resumo SHA-256 estão na mesma página. Um invasor troca os dois. O resumo ajuda?

Não: ele calcula o resumo do arquivo falso. Ajudaria se o resumo viesse de outro lugar confiável, ou se fosse assinado.

**Exemplo 5 (fatores).** Quais opções têm dois fatores? (a) senha e pergunta de segurança; (b) senha e código de um aplicativo no celular; (c) digital e chave física.

(b) e (c). Em (a), as duas são coisas que a pessoa sabe.

**Exemplo 6 (disponibilidade).** Quantas horas por ano um serviço de 99,9% pode ficar fora do ar? (Ano de 8760 h.)

$`0{,}001\cdot8760=8{,}76`$ h.

**Exemplo 7 (série e paralelo).** Um site depende de um servidor (99%) e de um banco de dados (99,5%). Qual é a disponibilidade? E se houver dois servidores independentes?

Série: $`0{,}99\cdot0{,}995=0{,}98505`$. Com dois servidores: $`1-0{,}01^2=0{,}9999`$, e $`0{,}9999\cdot0{,}995\approx0{,}9949`$.

## 8. Erros comuns

- **Achar que mensagem cifrada é mensagem íntegra.** Em muitas cifras, dá para alterar o texto cifrado sem conhecer a chave.
- **Chamar hash de cifra.** O hash não tem chave nem volta.
- **Usar MAC para provar autoria a terceiros.**
- **Contar dois segredos como dois fatores.**
- **Multiplicar disponibilidades em paralelo.** Multiplicam-se as **indisponibilidades**.
- **Usar MD5 ou SHA-1 para segurança.** Há colisões conhecidas para ambas.

## 9. Resumo

- Seis serviços: confidencialidade, integridade, autenticidade, não repúdio, controle de acesso e disponibilidade.
- Dígito verificador detecta acidente. MAC e assinatura detectam fraude.
- Hash: sem chave. MAC: chave compartilhada. Assinatura: chave privada, que dá não repúdio.
- Série multiplica disponibilidades. Paralelo multiplica indisponibilidades.

## Questões

**Nível 1: conceitos**

1. Indique o serviço principal: (a) recibo de leitura assinado; (b) cópia de segurança em outra cidade; (c) prontuário visível só para a equipe médica; (d) resumo assinado de um programa para baixar.
2. Qual é a diferença entre autenticação e controle de acesso?
3. Verdadeiro ou falso: (a) uma boa função hash não tem colisões; (b) o HMAC garante não repúdio; (c) cifrar uma mensagem garante que ela não foi alterada.

**Nível 2: aplicação**

4. Calcule o dígito verificador de 789100031550.
5. Um serviço promete 99,99% de disponibilidade. Quantos minutos por ano pode ficar fora do ar (8760 h)?
6. Três servidores independentes têm 95% de disponibilidade cada um, e basta um funcionar. Qual é a disponibilidade do conjunto?
7. Uma catraca aceita um cartão que transmite sempre o mesmo número. Que ataque é possível? Proponha uma correção.

**Nível 3: raciocínio**

8. Mostre que o dígito verificador do Exemplo 2 detecta todo erro em um único dígito.
9. O mesmo dígito detecta a troca de dois dígitos vizinhos? Mostre que a troca passa despercebida exatamente quando a diferença entre eles é 0 ou 5.
10. Uma função hash devolve só 16 bits. Quantas mensagens garantem uma colisão? Que nome tem o princípio usado?

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Não repúdio. (b) Disponibilidade. (c) Confidencialidade, por controle de acesso. (d) Integridade e autenticidade.
2. A autenticação confirma quem é. O controle de acesso decide o que essa pessoa pode fazer.
3. (a) Falso: colisões existem, só devem ser inviáveis de achar. (b) Falso: os dois lados têm a mesma chave. (c) Falso.
4. $`7+3\cdot8+9+3\cdot1+0+3\cdot0+0+3\cdot3+1+3\cdot5+5+3\cdot0=73`$. O dígito é 7.
5. $`0{,}0001\cdot8760\cdot60=52{,}56`$ minutos.
6. $`1-0{,}05^3=0{,}999875`$.
7. Repetição: basta gravar o número e reenviá-lo. Correção: a catraca envia um *nonce*, e o cartão responde com um MAC desse valor, calculado com uma chave que nunca é transmitida.
8. O erro muda a soma em $`e`$ ou $`3e`$, com $`1\le|e|\le9`$. Nem $`e`$ nem $`3e`$ é múltiplo de 10, pois 3 e 10 são primos entre si. Logo a soma deixa de ser múltiplo de 10.
9. Trocar os vizinhos $`a`$ e $`b`$, de pesos 1 e 3, muda a soma de $`a+3b`$ para $`b+3a`$. A diferença é $`2(a-b)`$, múltiplo de 10 se, e somente se, $`a-b`$ é múltiplo de 5, isto é, $`|a-b|=0`$ ou $`5`$.
10. Há $`2^{16}=65\,536`$ resumos. Com $`65\,537`$ mensagens, duas têm o mesmo resumo, pelo princípio da casa dos pombos. Na prática, algumas centenas já costumam bastar.

</details>

## No computador

[`aula03.py`](aula03.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 2](../aula-02-ataques) | [Início](../README.md) | [Aula 4](../aula-04-modelo-seguranca)
