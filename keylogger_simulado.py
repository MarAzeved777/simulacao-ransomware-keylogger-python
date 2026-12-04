textos = []

print("Teste de keylogger")
print("Digite 'sair' para finalizar.\n")

while True:
    texto = input("Texto: ")

    if texto.lower() == "sair":
        break

    textos.append(texto)

arquivo = open("entradas_teste.txt", "w", encoding="utf-8")

for texto in textos:
    arquivo.write(texto + "\n")

arquivo.close()

print("Teste finalizado.")
