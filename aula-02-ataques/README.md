# Aula 2 – Ataques a sistemas

**Conteúdo:** violações de segurança, categorias de ataque, ataques passivos e ativos, modelos de ataque a cifras, entropia de senhas e análise de risco.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- classificar um ataque como interrupção, interceptação, modificação ou fabricação;
- distinguir ataques passivos e ativos e indicar a defesa adequada a cada um;
- reconhecer os modelos de ataque usados para avaliar uma cifra;
- calcular a entropia de uma senha e comparar riscos.

O objetivo é **defensivo**: só protege bem quem sabe o que pode acontecer. Testar sistemas sem autorização do responsável é crime no Brasil (Lei nº 12.737/2012).

## 1. O que é um ataque

**Ataque** é uma ação que compromete a segurança de uma informação. É útil separar três ideias:

- **vulnerabilidade:** uma fraqueza, como uma senha óbvia ou um programa desatualizado;
- **ameaça:** alguém ou algo capaz de explorá-la;
- **risco:** a combinação da chance de acontecer com o tamanho do prejuízo.

Nem toda violação usa tecnologia. Uma ligação telefônica convincente, um crachá emprestado ou um funcionário que nega ter recebido um aviso também comprometem a informação.

## 2. As quatro categorias

Normalmente, a informação vai de uma **fonte** a um **destino**. O ataque interfere nesse fluxo.

| Categoria | O que acontece | Serviço atingido | Exemplo |
|---|---|---|---|
| Interrupção | a informação não chega | disponibilidade | servidor fora do ar |
| Interceptação | um terceiro tem acesso | confidencialidade | leitura de e-mails alheios |
| Modificação | a informação é alterada | integridade | valor de uma transferência trocado |
| Fabricação | informação falsa é inserida | autenticidade | mensagem em nome de outra pessoa |

![As quatro categorias de ataque](figura-1.png)

## 3. Passivos e ativos

**Passivo:** o atacante só observa. Nada muda no sistema, então é **difícil de detectar**. A defesa é a **prevenção**, principalmente cifrar os dados. Há dois tipos:

- leitura do conteúdo;
- **análise de tráfego:** mesmo com a mensagem cifrada, saber quem fala com quem, quando e quanto já informa muito.

**Ativo:** o atacante altera, cria ou interrompe. Deixa vestígios. É difícil de impedir por completo, e a defesa combina **detecção** e **recuperação**. Há quatro tipos:

- **personificação:** passar-se por outra pessoa;
- **repetição** (*replay*): reenviar uma mensagem antiga e legítima;
- **modificação** de mensagens;
- **negação de serviço:** sobrecarregar ou desligar um serviço.

Interceptação é passiva. As outras três categorias são ativas.

## 4. Ataques a uma cifra

Para avaliar uma cifra, supõe-se o que o adversário conhece. Do cenário mais fraco ao mais forte para ele:

| Modelo | O adversário tem |
|---|---|
| Só texto cifrado | mensagens cifradas |
| Texto claro conhecido | alguns pares (claro, cifrado) |
| Texto claro escolhido | a cifragem de textos que ele escolhe |
| Texto cifrado escolhido | a decifragem de textos que ele escolhe |

Pelo princípio de Kerckhoffs, ele sempre conhece o algoritmo. Uma boa cifra moderna deve resistir até ao último modelo.

## 5. Senhas e entropia

Se uma senha é escolhida **ao acaso**, com $`L`$ símbolos de um conjunto de $`N`$, há $`N^L`$ possibilidades. A **entropia**, em bits, é

```math
H=\log_2(N^L)=L\log_2N .
```

Ela mede quantas tentativas de "sim ou não" seriam necessárias. O ponto importante é a palavra *acaso*: "brasil2026" tem dez símbolos, mas está entre as primeiras tentativas de qualquer lista.

**O que protege de fato:** senhas longas e únicas para cada serviço, um gerenciador de senhas e a verificação em duas etapas.

## 6. Risco

Uma estimativa simples para comparar prioridades é

```math
\text{risco anual}=\text{ocorrências esperadas por ano}\times\text{prejuízo por ocorrência}.
```

Vale a pena adotar uma proteção quando a redução do risco supera o seu custo. O modelo é grosseiro: não mede danos como a perda de confiança.

## 7. Exemplos resolvidos

**Exemplo 1 (classificar).** Um funcionário encontra a senha de um colega em um papel e lê os arquivos dele. Depois entra na conta do chefe e inclui o próprio nome em uma lista de aumentos.

A leitura é interceptação, um ataque passivo à confidencialidade. A inclusão do nome é modificação, um ataque ativo à integridade.

**Exemplo 2 (repetição).** Uma ordem cifrada "libere o acesso à sala" é gravada e reenviada no dia seguinte. A cifra impediu o ataque?

Não. O atacante não precisou entender a mensagem. A defesa é incluir algo que muda, como data, hora ou um número usado uma única vez.

**Exemplo 3 (entropia).** Uma senha tem 8 letras minúsculas sorteadas. Calcule as possibilidades, a entropia e o tempo para testar todas a $`10^{10}`$ por segundo.

$`26^8=208\,827\,064\,576`$. $`H=8\log_226\approx37{,}6`$ bits. O tempo é de cerca de 21 s.

**Exemplo 4 (aumentar o alfabeto ou o comprimento?).** Compare 8 símbolos entre 94 (teclado) com 12 letras minúsculas, sorteados.

$`8\log_294\approx52{,}4`$ bits, contra $`12\log_226\approx56{,}4`$ bits. A senha mais longa vence, mesmo só com letras.

**Exemplo 5 (frase-senha).** Seis palavras são sorteadas de uma lista de 7776. Qual é a entropia?

$`6\log_27776\approx77{,}5`$ bits. É forte e fácil de memorizar, desde que as palavras sejam **sorteadas**, e não escolhidas.

**Exemplo 6 (modelo de ataque).** Um atacante intercepta mensagens que sempre começam com "Prezado cliente". Que modelo se aplica?

Texto claro conhecido, ao menos em parte. Ele sabe a que corresponde o início de cada mensagem.

**Exemplo 7 (risco).** Uma falha ocorre, em média, uma vez a cada 4 anos e custa 80.000 reais. Uma proteção de 12.000 reais por ano reduz a frequência a uma vez a cada 20 anos. Compensa?

Antes: $`0{,}25\cdot80\,000=20\,000`$ por ano. Depois: $`0{,}05\cdot80\,000=4\,000`$. A redução é de 16.000 reais, maior que o custo. Pelo modelo, compensa, com ganho de 4.000 reais por ano.

## 8. Erros comuns

- **Pensar que no ataque passivo ninguém age.** Há um atacante; ele só não altera nada.
- **Achar que cifrar resolve tudo.** A cifra não impede repetição, negação de serviço nem análise de tráfego.
- **Calcular a entropia de uma senha escolhida por uma pessoa com a fórmula do sorteio.**
- **Trocar letras por números parecidos** ("s3nh4") e considerar a senha forte. Os atacantes conhecem a troca.
- **Ignorar o fator humano.**

## 9. Resumo

- Quatro categorias: interrupção, interceptação, modificação e fabricação.
- Passivo: previne-se. Ativo: detecta-se e recupera-se.
- Uma cifra deve resistir mesmo com textos claros conhecidos ou escolhidos.
- $`H=L\log_2N`$, para senhas sorteadas. O comprimento pesa mais que o alfabeto.

## Questões

**Nível 1: conceitos**

1. Classifique em uma das quatro categorias: (a) um cabo de rede cortado de propósito; (b) um e-mail enviado em nome do diretor por outra pessoa; (c) um programa espião que registra o que é digitado; (d) uma nota alterada no sistema da escola.
2. Quais itens da questão 1 são ataques passivos?
3. Por que a análise de tráfego é útil ao adversário mesmo quando tudo está cifrado?

**Nível 2: aplicação**

4. Calcule o número de possibilidades e a entropia de um PIN de 6 dígitos sorteados. Por que ele é aceitável em um caixa eletrônico?
5. Quantas letras minúsculas sorteadas são necessárias para passar de 80 bits?
6. Um atacante testa $`10^{12}`$ senhas por segundo. Quanto tempo, no máximo, leva para testar todas as senhas de 10 símbolos entre 94? Dê a resposta em anos (1 ano = 365,25 dias).
7. Um incidente ocorre em média 2 vezes por ano e custa 3.000 reais. Uma proteção custa 5.000 reais por ano e elimina 90% das ocorrências. Compensa?

**Nível 3: raciocínio**

8. Uma cifra resiste ao ataque "só texto cifrado", mas não ao de "texto claro conhecido". Dê uma situação real em que ela falha.
9. Prove que acrescentar um símbolo a uma senha sorteada aumenta a entropia em $`\log_2N`$, e que dobrar o comprimento dobra a entropia.
10. Um site guarda as senhas cifradas com uma única chave. Outro guarda apenas um resumo (*hash*) lento de cada senha, com um valor aleatório diferente por usuário. Compare o que acontece se a base de dados e os arquivos do servidor vazam.

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Interrupção. (b) Fabricação. (c) Interceptação. (d) Modificação.
2. Só (c), quanto à coleta dos dados. A instalação do programa, por alterar o computador, é uma ação ativa.
3. Revela quem se comunica, quando, com que frequência e quanto. Um aumento repentino de mensagens pode anunciar uma ação.
4. $`10^6`$ possibilidades e $`6\log_210\approx19{,}9`$ bits. É pouco, mas o caixa bloqueia o cartão após poucas tentativas, o que impede a força bruta.
5. $`L>80/\log_226\approx17{,}02`$, então 18 letras.
6. $`94^{10}\approx5{,}39\cdot10^{19}`$. O tempo é de $`5{,}39\cdot10^7`$ s, cerca de 1,7 ano.
7. Risco atual: 6.000 reais. Depois: 600 reais. A redução, 5.400 reais, supera o custo por 400 reais. Compensa por pouco, e a decisão depende da confiança nas estimativas.
8. Mensagens com cabeçalhos ou saudações fixas, boletins meteorológicos em formato padrão ou arquivos cujo início é sempre igual.
9. $`(L+1)\log_2N-L\log_2N=\log_2N`$. E $`(2L)\log_2N=2(L\log_2N)`$.
10. No primeiro, a chave provavelmente vaza junto e revela todas as senhas. No segundo, não há o que decifrar: o atacante precisa testar palpites, um usuário de cada vez, e cada teste é lento.

</details>

## No computador

[`aula02.py`](aula02.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Aula 1](../aula-01-criptografia-seguranca) | [Início](../README.md) | [Aula 3](../aula-03-servicos-seguranca)
