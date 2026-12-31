# Criptografia

Curso em 22 aulas. A primeira parte apresenta os conceitos e a história da criptografia. A segunda desenvolve a Teoria dos Números que sustenta a criptografia de chave pública, até o RSA e o logaritmo discreto. Cada aula tem teoria, exemplos resolvidos, erros comuns, resumo, questões em três níveis com **gabarito comentado** e um código em Python que confere as contas.

> Os códigos e as chaves deste curso são **didáticos**. Os números são pequenos de propósito. Em sistemas reais, use bibliotecas consagradas e mantidas.

## Parte 1 – Conceitos e história

| Aula | Assunto |
|---|---|
| 1 | [Criptografia e segurança da informação](aula-01-criptografia-seguranca) |
| 2 | [Ataques a sistemas](aula-02-ataques) |
| 3 | [Serviços de segurança](aula-03-servicos-seguranca) |
| 4 | [Modelo de segurança em rede](aula-04-modelo-seguranca) |
| 5 | [Criptografia na Antiguidade: Cítala e César](aula-05-antiguidade) |
| 6 | [Idade Média: cifras monoalfabéticas e análise de frequências](aula-06-idade-media) |
| 7 | [Idade Moderna: cifras homofônicas e de Vigenère](aula-07-idade-moderna) |
| 8 | [Século XX: máquinas, sigilo perfeito e cifras de bloco](aula-08-seculo-xx) |
| 9 | [Atualidade: chave pública, assinaturas e certificados](aula-09-atualidade) |

## Parte 2 – Teoria dos Números

| Aula | Assunto |
|---|---|
| 10 | [Divisibilidade e números primos](aula-10-numeros-primos) |
| 11 | [Algoritmo da divisão, mdc e mmc](aula-11-algoritmo-divisao) |
| 12 | [Algoritmo de Euclides](aula-12-algoritmo-euclides) |
| 13 | [Crivo de Eratóstenes e distribuição dos primos](aula-13-crivo-primos) |
| 14 | [Aritmética modular: congruências](aula-14-aritmetica-modular) |
| 15 | [Operações com classes de congruência](aula-15-classes-congruencia) |
| 16 | [Divisão modular](aula-16-divisao-modular) |
| 17 | [Teorema de Fermat](aula-17-teorema-fermat) |
| 18 | [Testes de primalidade de Fermat e de Miller-Rabin](aula-18-testes-primalidade) |
| 19 | [Teorema de Euler](aula-19-teorema-euler) |
| 20 | [Teorema chinês dos restos](aula-20-teorema-chines) |

## Parte 3 – Criptografia de chave pública

| Aula | Assunto |
|---|---|
| 21 | [RSA](aula-21-rsa) |
| 22 | [Logaritmo discreto e troca de chaves](aula-22-logaritmo-discreto) |

## Como estudar

1. Leia a teoria com lápis e papel e refaça as contas sem olhar.
2. Refaça os exemplos.
3. Resolva as questões e só depois abra o **Gabarito comentado**, no fim da aula.

As fórmulas aparecem formatadas na página do GitHub, no navegador.

## Como rodar os códigos

Com Python 3.9 ou mais novo, instale as bibliotecas uma única vez e rode a aula desejada:

```
pip install -r requirements.txt
python aula-01-criptografia-seguranca/aula01.py
```

O programa para com um aviso se algum resultado não coincidir com o do texto. As demonstrações não são conferidas pelo código.

## Material de referência

A sequência dos assuntos segue material da Universidade Federal Fluminense (UFF) e da Fundação CECIERJ/CEDERJ. As aulas 1 a 9 correspondem a *Introdução à Criptografia*, de Celso José da Costa e Luiz Manoel Silva de Figueiredo (2005). As aulas 10 a 22 correspondem às aulas 1 a 13 de *Números primos e criptografia de chave pública*, de Luiz Manoel Silva de Figueiredo (2006). As apostilas não estão incluídas aqui. Os textos, as figuras e as questões deste repositório foram escritos para este curso, com datas revistas e temas atualizados.
