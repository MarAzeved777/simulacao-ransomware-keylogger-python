from pathlib import Path
from cryptography.fernet import Fernet

pasta = Path(__file__).parent / "arquivos_teste"
pasta.mkdir(exist_ok=True)

arquivo = pasta / "documento_teste.txt"
copia = pasta / "documento_teste.txt.enc"
chave = pasta / "chave.key"

if not arquivo.exists():
    arquivo.write_text("Meu arquivo de teste para o projeto da DIO.")

if not chave.exists():
    senha = Fernet.generate_key()
    chave.write_bytes(senha)

senha = chave.read_bytes()
criptografia = Fernet(senha)

texto = arquivo.read_bytes()
copia.write_bytes(criptografia.encrypt(texto))

print("Teste de criptografia realizado.")
print("Arquivo original mantido.")
print("Chave salva em:", chave.name)
