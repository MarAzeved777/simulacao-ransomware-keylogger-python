# Simulação de Ransomware e Keylogger com Python

## Sobre o projeto

Esse projeto faz parte de um desafio da DIO que estou desenvolvendo para praticar Python e aprender mais sobre segurança da informação.

Escolhi trabalhar com dois tipos de ameaças digitais: ransomware e keylogger. Quero entender como funcionam, quais riscos podem trazer e como podemos nos proteger.

As atividades serão feitas com arquivos de teste e entradas simuladas, sem afetar dados de outras pessoas.

## O que vou fazer

### Ransomware

Vou criar uma simulação simples de criptografia de arquivos utilizando Python.

Nessa parte, pretendo:
- Criar arquivos para teste.
- Criptografar um arquivo fictício.
- Salvar a chave utilizada na criptografia.
- Criar outro script para recuperar o arquivo.
- Demonstrar uma mensagem semelhante à utilizada em ataques de ransomware.

### Keylogger

Vou estudar como funciona um programa que registra informações digitadas pelo teclado.

Para essa demonstração, vou utilizar entradas simuladas, sem capturar o que outras pessoas digitam ou executar o programa escondido.

Também quero entender como esse tipo de ameaça pode comprometer informações pessoais.

## Ferramentas utilizadas

- Python
- GitHub
- Biblioteca Cryptography (Fernet)

## Segurança e prevenção

Além das simulações, vou pesquisar algumas maneiras de evitar esse tipo de ameaça, como:

- Utilizar antivírus atualizado.
- Manter o firewall ativado.
- Evitar arquivos e links suspeitos.
- Fazer cópias de segurança dos arquivos.
- Utilizar ambientes isolados para testes.

## Objetivo

Quero usar esse desafio para sair um pouco da teoria e começar a desenvolver coisas na prática.

Vou registrar aqui os códigos, os testes e o que for aprendendo durante o desenvolvimento do projeto.

**Importante:** todas as simulações serão feitas de forma controlada, utilizando dados fictícios e sem prejudicar outros sistemas ou usuários.

## Testes realizados

Consegui testar a parte de criptografia e recuperação usando o Google Colab.

Primeiro, criei um arquivo de teste e fiz a criptografia dele. Depois utilizei a chave gerada para recuperar o conteúdo.

O resultado foi positivo: consegui recuperar o texto original sem perder as informações.

Os testes foram feitos com um arquivo fictício, apenas para estudar o funcionamento desse processo.

### Teste do keylogger simulado

Fiz um teste pelo Google Colab para ver se o código estava funcionando. Digitei algumas palavras, como "pato" e "ratos", e depois digitei "sair" para encerrar.

O programa salvou o que foi digitado no arquivo `entradas_teste.txt`. Depois abri o arquivo e confirmei que as palavras estavam lá.

Foi uma simulação simples, com textos digitados manualmente. A ideia foi entender como funciona o registro de entradas, sem capturar teclas escondido ou monitorar outras pessoas.
