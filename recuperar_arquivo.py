from pathlib import Path
from cryptography.fernet import Fernet

# Local dos arquivos de teste
pasta = Path("arquivos_teste")

arquivo_criptografado = pasta / "documento_teste.txt.enc"
arquivo_chave = pasta / "chave.key"
arquivo_recuperado = pasta / "documento_recuperado.txt"

# Verifica se os arquivos necessários existem
if not arquivo_criptografado.exists() or not arquivo_chave.exists():
    print("Erro: arquivo criptografado ou chave não encontrado.")
else:
    # Recupera a chave
    chave = arquivo_chave.read_bytes()
    cipher = Fernet(chave)

    # Descriptografa o documento
    conteudo = arquivo_criptografado.read_bytes()
    conteudo_original = cipher.decrypt(conteudo)

    # Salva o documento recuperado
    arquivo_recuperado.write_bytes(conteudo_original)

    print("Documento recuperado com sucesso!")
