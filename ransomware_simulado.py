from pathlib import Path
from cryptography.fernet import Fernet

# Pasta exclusiva para os arquivos de teste
PASTA = Path("arquivos_teste")
PASTA.mkdir(exist_ok=True)

# Cria um arquivo fictício
arquivo = PASTA / "documento_teste.txt"

if not arquivo.exists():
    arquivo.write_text("Este é um arquivo fictício para fins educacionais.")

# Gera uma chave de criptografia
chave = Fernet.generate_key()
cipher = Fernet(chave)

# Criptografa somente o arquivo de teste
conteudo = arquivo.read_bytes()
arquivo.write_bytes(cipher.encrypt(conteudo))

print("Simulação concluída: arquivo de teste criptografado.")
print("Guarde a chave para realizar a recuperação.")
print(chave.decode())
