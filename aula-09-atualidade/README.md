# Aula 9 – Atualidade: chave pública, assinaturas e certificados

**Conteúdo:** representação digital, distribuição de chaves, protocolo dos três passos, chave pública, criptografia híbrida, assinatura digital, certificados e computação quântica.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- representar textos em bits;
- explicar o problema da distribuição de chaves e a ideia da chave pública;
- descrever a criptografia híbrida, a assinatura digital e o certificado;
- dizer o que muda, e o que não muda, com os computadores quânticos.

## 1. Mensagens são números

O código **ASCII** associa a cada caractere um número de 0 a 127, escrito com 7 bits. As maiúsculas vão de A = 65 a Z = 90. O padrão **Unicode**, com a codificação UTF-8, amplia a ideia para todos os alfabetos.

PAZ em ASCII: 80, 65, 90, ou 1010000 1000001 1011010.

Transformada em números, a mensagem pode ser cifrada com **contas**. É isso que abre caminho para a matemática das próximas aulas.

## 2. O problema de dois mil anos

Nas cifras simétricas, Alice e Bob precisam combinar a chave **antes**, por um caminho seguro. Mas, se há um caminho seguro, por que não usá-lo para a mensagem?

### Uma ideia: três passos

Imagine uma caixa com lugar para dois cadeados.

1. Alice tranca com o cadeado dela e envia.
2. Bob acrescenta o dele e devolve.
3. Alice retira o seu e envia de novo. Bob abre.

Nenhuma chave viajou. Para funcionar com cifras, é preciso que elas **comutem**: retirar a de Alice mesmo com a de Bob por cima. César comuta. Mas isso basta? O Exemplo 3 mostra que não.

## 3. Chave pública

Em 1976, **Whitfield Diffie e Martin Hellman** publicaram o artigo *New Directions in Cryptography*. Propunham um sistema em que cada pessoa tem **duas chaves ligadas matematicamente**:

- a **pública**, que todos podem conhecer, serve para cifrar;
- a **privada**, só do dono, serve para decifrar.

E mostraram como duas pessoas combinam um segredo por um canal aberto (Aula 22).

O segredo está em **funções de mão única**: fáceis em um sentido e inviáveis no outro. Multiplicar dois primos grandes é rápido. Descobrir os primos a partir do produto não é, com os métodos conhecidos.

Em 1977, **Rivest, Shamir e Adleman** criaram o primeiro sistema completo, o **RSA** (Aula 21). Em 1997, soube-se que James Ellis, Clifford Cocks e Malcolm Williamson, do serviço britânico GCHQ, haviam chegado a ideias equivalentes entre 1969 e 1974, em segredo.

## 4. Criptografia híbrida

As operações de chave pública são muito mais lentas que as simétricas. Na prática, combinam-se as duas:

1. sorteia-se uma chave simétrica de sessão;
2. cifra-se a mensagem com ela (por exemplo, com AES);
3. protege-se **só a chave de sessão** com chave pública.

![Criptografia híbrida](figura-1.png)

O PGP popularizou o esquema em 1991. O TLS, que protege as páginas da internet, e os aplicativos de mensagens usam variações dele.

## 5. Assinatura digital

Agora a **privada** é usada primeiro. Para assinar um documento, Bob:

1. calcula o resumo (*hash*) do documento;
2. aplica ao resumo uma operação que só a sua chave privada permite.

Qualquer pessoa confere com a chave pública de Bob. Se o documento mudar um único caractere, o resumo muda, e a conferência falha. A assinatura dá **integridade, autenticidade e não repúdio**. Não dá sigilo: o documento continua legível.

| | Quem faz | Com que chave |
|---|---|---|
| Cifrar para Bob | qualquer um | pública de Bob |
| Decifrar | Bob | privada de Bob |
| Assinar | Bob | privada de Bob |
| Conferir a assinatura | qualquer um | pública de Bob |

## 6. Certificados

Como saber que a chave pública é mesmo de Bob? Uma **autoridade certificadora** (AC) confere a identidade e assina um **certificado** com o nome, a chave e a validade. Quem confia na AC confia no certificado. As AC formam uma cadeia, que termina em uma **AC raiz**. No Brasil, a raiz da ICP-Brasil é operada pelo Instituto Nacional de Tecnologia da Informação (ITI).

Certificados podem ser **revogados** antes do prazo, por exemplo, se a chave privada vazar.

## 7. O computador quântico

Em 1994, Peter Shor mostrou que um computador quântico grande e estável fatoraria inteiros e calcularia logaritmos discretos com rapidez. **RSA, Diffie-Hellman e curvas elípticas cairiam.** Para cifras simétricas, o algoritmo de Grover (1996) apenas reduz o esforço à raiz quadrada: uma chave de 256 bits passaria a valer como uma de 128.

Máquinas capazes disso não existem hoje, mas dados gravados agora poderiam ser decifrados no futuro. Há duas respostas diferentes:

- **criptografia pós-quântica:** algoritmos para computadores comuns, baseados em outros problemas. Em agosto de 2024, o NIST publicou os três primeiros padrões: ML-KEM (FIPS 203), para combinar chaves, e ML-DSA e SLH-DSA (FIPS 204 e 205), para assinaturas;
- **distribuição quântica de chaves:** usa propriedades da luz para perceber a escuta. O protocolo BB84, de Bennett e Brassard, é de 1984. Exige equipamento especial.

## 8. Exemplos resolvidos

**Exemplo 1 (ASCII).** Decodifique 1000011 1001000 1000001 1010110 1000101.

67, 72, 65, 86, 69: CHAVE.

**Exemplo 2 (três passos com César).** Alice usa $`k=2`$ e Bob, $`k=5`$. A mensagem é a letra E (4).

Alice envia $`4+2=6`$. Bob devolve $`6+5=11`$. Alice retira: $`11-2=9`$. Bob retira: $`9-5=4`$. É E.

**Exemplo 3 (Eva escuta).** No Exemplo 2, Eva viu 6, 11 e 9. Ela descobre a mensagem?

Sim. $`11-6=5`$ é a chave de Bob, e $`9-5=4`$. Também vale $`6+9-11=4`$. O protocolo só é seguro com uma cifra que comute **e** resista a esse tipo de comparação.

**Exemplo 4 (um RSA minúsculo).** A chave pública é $`(n,e)=(33,3)`$, e a privada é $`d=7`$. Cifra-se elevando a $`e`$ e tomando o resto por $`n`$. Cifre e decifre $`m=4`$.

$`4^3=64`$, resto 31. Decifrando: $`31^7`$ deixa resto 4 na divisão por 33. A explicação está na Aula 21.

**Exemplo 5 (que chave usar?).** Alice quer enviar um contrato a Bob, assinado e em sigilo. Que chaves usa, e em que ordem?

Assina com a **privada dela** e cifra tudo para a **pública de Bob**. Bob decifra com a privada dele e confere com a pública de Alice.

**Exemplo 6 (híbrida).** Um arquivo de 1 GB será enviado a 3 pessoas. Quantas vezes o arquivo é cifrado?

Uma só, com uma chave de sessão. Essa chave, de 128 ou 256 bits, é protegida 3 vezes, uma para cada chave pública.

**Exemplo 7 (Grover).** Com a redução à raiz quadrada, quantos testes exigiria uma chave de 128 bits?

$`\sqrt{2^{128}}=2^{64}`$. Por isso, para proteção de longo prazo, recomendam-se 256 bits.

## 9. Erros comuns

- **Cifrar com a própria chave pública** para enviar a outra pessoa. Usa-se a do **destinatário**.
- **Achar que assinar esconde o conteúdo.**
- **Achar que chave pública substituiu a simétrica.** Elas trabalham juntas.
- **Dizer que certificado garante boa-fé.** Ele garante a ligação entre nome e chave.
- **Dizer que o computador quântico quebra toda a criptografia.** Cifras simétricas e *hash* resistem com tamanhos maiores.
- **Confundir pós-quântica com quântica.**

## 10. Resumo

- Chave pública cifra e confere. Chave privada decifra e assina.
- A híbrida une a velocidade da simétrica à praticidade da pública.
- Assinatura é feita sobre o resumo do documento.
- Certificados ligam pessoas a chaves.
- RSA e logaritmo discreto cairiam com computadores quânticos grandes, e a transição para novos padrões já começou.

## Questões

**Nível 1: conceitos**

1. Escreva SOL em ASCII de 7 bits.
2. Complete: para enviar um segredo a Carla, uso a chave ____ de ____. Para conferir uma assinatura de Carla, uso a chave ____ de ____.
3. O que é uma função de mão única? Dê um exemplo.

**Nível 2: aplicação**

4. No protocolo dos três passos com César, Eva observa 10, 3 e 19 (de 0 a 25). Ache a mensagem.
5. Com a chave pública $`(33,3)`$, cifre $`m=5`$ e confira com $`d=7`$.
6. Quantos caracteres diferentes cabem em 7 bits? E em 8?
7. Um site apresenta um certificado válido, mas emitido para outro endereço. O navegador deve aceitar? Por quê?

**Nível 3: raciocínio**

8. No protocolo dos três passos com XOR, Eva vê $`m\oplus a`$, $`m\oplus a\oplus b`$ e $`m\oplus b`$. Prove que ela recupera $`m`$.
9. Por que se assina o resumo, e não o documento inteiro? O que aconteceria se a função *hash* permitisse encontrar colisões?
10. Alguém grava hoje conversas protegidas por RSA para decifrá-las daqui a 20 anos. Que tipo de informação está em risco? Que medidas ajudam?

<details>
<summary><b>Gabarito comentado</b></summary>

1. S = 83, O = 79, L = 76: 1010011 1001111 1001100.
2. Pública, de Carla. Pública, de Carla.
3. É fácil de calcular e inviável de inverter. Exemplo: multiplicar dois primos grandes. Outro: uma função *hash*.
4. $`m=10+19-3=26`$, que é 0 módulo 26: a letra A.
5. $`5^3=125`$, resto 26. $`26^7`$ deixa resto 5.
6. $`2^7=128`$ e $`2^8=256`$.
7. Não. O certificado prova que a chave é do outro endereço. Pode ser engano de configuração ou um intermediário.
8. $`(m\oplus a)\oplus(m\oplus a\oplus b)\oplus(m\oplus b)`$: cada $`a`$ e cada $`b`$ aparece duas vezes e se cancela. O $`m`$ aparece três vezes, e sobra um. O resultado é $`m`$.
9. O resumo é curto, e a operação com a chave privada é lenta. Com colisões, alguém prepararia dois documentos de mesmo resumo, pediria a assinatura do inofensivo e a usaria no outro.
10. O que ainda será sensível em 20 anos: prontuários, segredos de Estado, dados pessoais. Ajudam a troca de chaves pós-quântica (de preferência combinada com a atual) e guardar o mínimo necessário.

</details>

## No computador

[`aula09.py`](aula09.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 8](../aula-08-seculo-xx) | [Início](../README.md) | [Aula 10](../aula-10-numeros-primos)
