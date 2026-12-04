# Simulação de Ransomware e Keylogger com Python

## Sobre o projeto

Esse projeto faz parte de um desafio da DIO que estou fazendo para praticar Python e aprender mais sobre segurança da informação.

Escolhi ransomware e keylogger porque queria entender melhor como funcionam esses tipos de ameaça e quais problemas podem causar.

Os testes foram feitos com arquivos fictícios e textos digitados manualmente.

## O que foi feito

### Ransomware

Fiz um código em Python para simular a criptografia de um arquivo.

Com ele, consegui:

- Criar um arquivo para teste.
- Criptografar o arquivo.
- Salvar a chave utilizada.
- Criar outro código para recuperar o arquivo.
- Criar uma mensagem simulando um aviso de ransomware.

O arquivo original foi mantido, e a recuperação foi feita usando a chave salva.

### Keylogger

Também fiz uma simulação para entender como funciona o registro de textos digitados.

O programa recebe as palavras que digito, guarda em uma lista e depois salva tudo em um arquivo de texto.

Nesse teste, não fiz captura escondida do teclado. Digitei as palavras manualmente para testar o funcionamento do código.

## Arquivos do projeto

- `ransomware_simulado.py`: código usado para criptografar o arquivo de teste.
- `recuperar_arquivo.py`: código usado para recuperar o arquivo.
- `keylogger_simulado.py`: simulação de registro de textos digitados.
- `mensagem_teste.txt`: mensagem criada para a simulação.
- `requirements.txt`: lista a biblioteca necessária para executar os códigos.

## Ferramentas utilizadas

- Python
- GitHub
- Google Colab
- Cryptography (Fernet)

## Como executar

Primeiro, instale a biblioteca utilizada no projeto:

```bash
pip install -r requirements.txt
```

Depois, execute o arquivo Python que deseja testar.

## Segurança e prevenção

Enquanto estudava essas ameaças, também pesquisei alguns cuidados que ajudam a evitar problemas:

- Manter o antivírus atualizado.
- Não abrir arquivos ou links suspeitos.
- Deixar o firewall ativado.
- Fazer backup dos arquivos importantes.
- Ter cuidado ao executar programas desconhecidos.

## Objetivo

Quis usar esse desafio para praticar um pouco do que estou aprendendo e começar a mexer mais com Python.

Ainda estou no começo, então esse projeto foi uma oportunidade de aprender criando os códigos e testando cada parte.

## Testes realizados

Usei o Google Colab para testar os códigos.

Na parte do ransomware, criei um arquivo fictício, fiz a criptografia e depois usei a chave salva para recuperar o conteúdo. Consegui recuperar o texto original normalmente.

No teste do keylogger, digitei algumas palavras, como "pato" e "ratos", e depois digitei "sair" para encerrar o programa.

Depois abri o arquivo `entradas_teste.txt` e conferi se as palavras tinham sido salvas. Estavam lá.

Todos os testes foram feitos com dados fictícios e de forma controlada.
