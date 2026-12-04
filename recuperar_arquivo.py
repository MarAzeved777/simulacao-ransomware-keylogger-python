from pathlib import Path
from cryptography.fernet import Fernet

pasta = Path(__file__).parent / "arquivos_teste"

arquivo = pasta / "documento_teste.txt.enc"
chave = pasta / "chave.key"
recuperado = pasta / "documento_recuperado.txt"

if arquivo.exists() and chave.exists():
    senha = chave.read_bytes()
    criptografia = Fernet(senha)

    texto = arquivo.read_bytes()
    original = criptografia.decrypt(texto)

    recuperado.write_bytes(original)

    print("Arquivo recuperado com sucesso!")

else:
    print("Arquivos necessarios nao encontrados.")
