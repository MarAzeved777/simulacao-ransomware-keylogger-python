# Simulação de Ransomware e Keylogger com Python

## Sobre o projeto

Este projeto foi desenvolvido como parte de um desafio da Digital Innovation One (DIO), com o objetivo de praticar conceitos de Python e segurança da informação.

A proposta foi estudar, de forma controlada e educativa, o funcionamento básico de duas ameaças digitais: ransomware e keylogger.

Todos os testes foram realizados utilizando arquivos fictícios e textos digitados manualmente, sem comprometer arquivos pessoais ou informações de terceiros.

## Ambiente de desenvolvimento

Os testes foram realizados inicialmente no Google Colab e posteriormente reproduzidos no Windows.

**Ambiente utilizado nos testes do Windows:**

- Sistema operacional: Windows
- Terminal: Windows PowerShell 5.1
- Linguagem: Python 3.13.17
- Biblioteca de criptografia: Cryptography 51.0.1
- Controle de versão: Git
- Repositório: GitHub

## O que foi desenvolvido

### 1. Simulação de Ransomware

Foi desenvolvido um script em Python utilizando a biblioteca Cryptography, com o recurso Fernet, para simular a criptografia de arquivos.

Durante os testes:

- Foi utilizado um arquivo fictício como conteúdo de teste.
- O programa realizou a criptografia de uma cópia do arquivo.
- Uma chave de criptografia foi gerada e utilizada no processo.
- Foi desenvolvido um segundo script para recuperar o conteúdo.
- O arquivo original foi preservado durante a simulação.

A recuperação foi validada por meio da comparação dos hashes SHA-256 do arquivo original e do arquivo recuperado.

**Resultado:** os hashes apresentaram correspondência (`True`), confirmando que o conteúdo foi recuperado corretamente.

### 2. Simulação de Keylogger

Foi desenvolvido um programa em Python para demonstrar o registro de textos digitados manualmente pelo usuário.

Durante a execução:

- O programa solicita a entrada de textos pelo terminal.
- As entradas são armazenadas durante a execução.
- O comando `sair` encerra a simulação.
- Os textos registrados são salvos em um arquivo chamado `entradas_teste.txt`.

Não foi realizada captura oculta do teclado ou monitoramento de outras atividades do computador.

## Estrutura do projeto

```text
simulacao-ransomware-keylogger-python/
│
├── ransomware_simulado.py
├── recuperar_arquivo.py
├── keylogger_simulado.py
├── mensagem_teste.txt
├── requirements.txt
├── README.md
│
└── evidencias/
    ├── 01_clonagem.png
    ├── 02_python_instalado.png
    ├── 03_ambiente_virtual.png
    ├── 04_dependencias.png
    ├── 05_criptografia.png
    ├── 06_recuperacao.png
    └── 07_keylogger.png
```

Os arquivos gerados durante a execução, como chaves, arquivos criptografados e registros de teste, não fazem parte dos arquivos permanentes do repositório.

## Como executar no Windows

### 1. Clonar o repositório

Abra o PowerShell e execute:

```powershell
git clone https://github.com/MarAzeved777/simulacao-ransomware-keylogger-python.git

cd simulacao-ransomware-keylogger-python
```

### 2. Criar o ambiente virtual

```powershell
python -m venv venv
```

Ativar o ambiente:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

.\venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### 4. Executar a simulação de ransomware

```powershell
python .\ransomware_simulado.py
```

### 5. Recuperar o arquivo

```powershell
python .\recuperar_arquivo.py
```

### 6. Executar a simulação de Keylogger

```powershell
python .\keylogger_simulado.py
```

Digite os textos solicitados pelo programa e utilize `sair` para finalizar.

O resultado poderá ser consultado no arquivo `entradas_teste.txt`.

## Testes realizados

Os testes foram executados no Windows PowerShell, utilizando Python 3.13.17 e a biblioteca Cryptography 51.0.1.

**Resultados obtidos:**

| Teste | Resultado |
|---|---|
| Instalação do Python | Concluído |
| Criação do ambiente virtual | Concluído |
| Instalação da Cryptography | Concluído |
| Execução da criptografia | Sucesso |
| Preservação do arquivo original | Confirmada |
| Recuperação do arquivo | Sucesso |
| Comparação SHA-256 | True |
| Execução da simulação de Keylogger | Sucesso |
| Registro dos textos em arquivo | Confirmado |

## Evidências

As evidências das execuções estão organizadas na pasta `evidencias`.

As capturas demonstram:

1. Clonagem do repositório pelo Git.
2. Instalação e verificação do Python.
3. Criação e ativação do ambiente virtual.
4. Instalação da biblioteca Cryptography.
5. Execução da simulação de ransomware.
6. Recuperação do arquivo e comparação dos hashes.
7. Execução do Keylogger simulado e registro das entradas.

## Segurança e prevenção

Durante o desenvolvimento também foram estudadas algumas práticas importantes de prevenção contra ameaças digitais:

- Manter o sistema operacional e antivírus atualizados.
- Evitar abrir links e arquivos de origem desconhecida.
- Manter o firewall ativado.
- Realizar backups frequentes dos arquivos importantes.
- Evitar executar programas desconhecidos.
- Utilizar senhas fortes e autenticação em dois fatores.

## Objetivo e aprendizado

O principal objetivo foi aplicar conhecimentos iniciais de Python em um contexto de segurança da informação.

O desafio permitiu praticar:

- Manipulação de arquivos com Python.
- Criptografia e recuperação de dados.
- Utilização de bibliotecas externas.
- Criação e utilização de ambientes virtuais.
- Execução de scripts pelo terminal.
- Utilização do Git e GitHub.
- Documentação e registro de evidências técnicas.

Este projeto tem finalidade exclusivamente educacional e foi desenvolvido em ambiente controlado, utilizando dados fictícios.

---

**Projeto desenvolvido como parte do desafio da Digital Innovation One (DIO).**

## Objetivo

Estou começando a aprender Python e sei que ainda tenho bastante coisa para estudar. Esse desafio foi uma oportunidade de praticar, mexer com os códigos e entender melhor como essas ameaças funcionam.
