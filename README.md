# Simulação de Ransomware e Keylogger com Python

## Sobre o projeto

Esse projeto faz parte de um desafio da DIO que estou fazendo para praticar Python e aprender mais sobre segurança da informação.

Escolhi ransomware e keylogger para estudar porque queria entender melhor como funcionam esses tipos de ameaça e o que eles podem causar.

Os testes foram feitos com arquivos fictícios e textos digitados manualmente.

## O que foi feito

### Ransomware

Fiz um código em Python para testar a criptografia de um arquivo.

Consegui:
- Criar um arquivo de teste.
- Criptografar o arquivo.
- Salvar a chave utilizada.
- Criar um segundo código para recuperar o arquivo.
- Criar uma mensagem simulando um aviso de ransomware.

### Keylogger

Fiz uma simulação para registrar textos digitados.

O programa recebe as palavras que digito, guarda em uma lista e depois salva tudo em um arquivo de texto.

Foi uma forma de entender melhor como funciona o registro de informações digitadas, mas sem fazer captura escondida do teclado.

## Ferramentas utilizadas

- Python
- GitHub
- Cryptography (Fernet)
- requirements.txt

   ## Como executar

Para usar os códigos, primeiro é preciso instalar a biblioteca:

pip install -r requirements.txt

Depois é só executar o arquivo Python que quiser testar.
## Segurança e prevenção

Alguns cuidados que ajudam a evitar essas ameaças:

- Manter o antivírus atualizado.
- Não abrir arquivos ou links suspeitos.
- Deixar o firewall ativado.
- Fazer backup dos arquivos.
- Ter cuidado ao executar programas desconhecidos.

## Objetivo

Quis usar esse desafio para praticar um pouco do que estou aprendendo e começar a mexer mais com Python.

Ainda estou no começo, então foi uma oportunidade de aprender criando os códigos e testando cada parte.

## Testes realizados

Usei o Google Colab para testar os códigos.

No ransomware, criei um arquivo fictício, fiz a criptografia e depois usei a chave salva para recuperar o conteúdo. O texto voltou normalmente.

No keylogger, digitei algumas palavras, como "pato" e "ratos", e depois usei a palavra "sair" para encerrar o programa.

Depois abri o arquivo `entradas_teste.txt` e conferi se as palavras tinham sido salvas. Estavam lá.

Todos os testes foram feitos com dados fictícios e de forma controlada.
