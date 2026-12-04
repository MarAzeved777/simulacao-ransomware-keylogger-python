# Simulação de Ransomware e Keylogger com Python

## Sobre o projeto

Esse projeto faz parte de um desafio da DIO. A ideia foi colocar em prática um pouco do que estou aprendendo sobre Python e segurança da informação.

Escolhi trabalhar com ransomware e keylogger porque queria entender melhor como essas ameaças funcionam e quais problemas podem causar.

Fiz os testes usando arquivos fictícios e textos digitados por mim, sem mexer em arquivos pessoais.

## O que eu fiz

### Ransomware

Fiz um código em Python para simular a criptografia de um arquivo.

Durante os testes, criei um arquivo, criptografei uma cópia dele e depois consegui recuperar o conteúdo usando a chave salva.

Também criei uma mensagem para representar o aviso que poderia aparecer em uma situação de ransomware.

O arquivo original foi mantido durante todo o teste.

### Keylogger

Nessa parte, fiz uma simulação de registro de textos digitados.

O programa pede que eu digite algumas palavras, guarda essas informações e depois salva tudo em um arquivo de texto.

Não fiz captura escondida do teclado. Digitei os textos manualmente para testar como funciona esse tipo de registro.

## Arquivos do projeto

- `ransomware_simulado.py`: código usado na simulação de criptografia.
- `recuperar_arquivo.py`: código usado para recuperar o arquivo.
- `keylogger_simulado.py`: simulação de registro de textos digitados.
- `mensagem_teste.txt`: mensagem criada para o teste.
- `requirements.txt`: arquivo com a biblioteca necessária para o projeto.

## Ferramentas utilizadas

- Python
- GitHub
- Google Colab
- Cryptography (Fernet)

## Como executar

Primeiro, instale a biblioteca utilizada:

```bash
pip install -r requirements.txt
```

Depois, abra o terminal na pasta do projeto e execute o arquivo que deseja testar.

Para fazer a criptografia:

```bash
python ransomware_simulado.py
```

Para recuperar o arquivo:

```bash
python recuperar_arquivo.py
```

Para testar o registro de textos:

```bash
python keylogger_simulado.py
```

Nesse último teste, digite algumas palavras e escreva `sair` para encerrar.

## Segurança e prevenção

Também pesquisei alguns cuidados que ajudam a evitar esse tipo de ameaça:

- Manter o antivírus atualizado.
- Evitar abrir links e arquivos suspeitos.
- Manter o firewall ativado.
- Fazer backup dos arquivos importantes.
- Ter cuidado ao executar programas desconhecidos.

## Testes realizados

Fiz os testes pelo Google Colab.

Na parte do ransomware, criei um arquivo de teste, criptografei uma cópia e depois consegui recuperar o conteúdo usando a chave salva.

Na simulação de keylogger, digitei algumas palavras, como "pato" e "ratos", e depois escrevi "sair" para encerrar o programa.

Em seguida, abri o arquivo `entradas_teste.txt` e conferi se as palavras tinham sido salvas corretamente.

Os testes funcionaram como esperado. Ainda não testei os arquivos diretamente no meu computador.

## Objetivo

Estou começando a aprender Python e sei que ainda tenho bastante coisa para estudar. Esse desafio foi uma oportunidade de praticar, mexer com os códigos e entender melhor como essas ameaças funcionam.
