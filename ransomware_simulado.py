from pathlib import Path
from cryptography.fernet import Fernet

# Pasta exclusiva para testes
pasta = Path("arquivos_teste")
pasta.mkdir(exist_ok=True)

arquivo = pasta / "documento_teste.txt"
arquivo_criptografado = pasta / "documento_teste.txt.enc"
chave_arquivo = pasta / "chave.key"

# Cria um documento fictício
arquivo.write_text(
    "Este é um documento fictício para simulação educacional."
)

# Gera e salva a chave
chave = Fernet.generate_key()
chave_arquivo.write_bytes(chave)

# Criptografa uma cópia do documento
cipher = Fernet(chave)
conteudo = arquivo.read_bytes()
arquivo_criptografado.write_bytes(cipher.encrypt(conteudo))

print("Simulação concluída!")
print("Arquivo de teste criptografado.")
print("Chave salva na pasta de testes.")

print("Ambiente de teste controlado.")
