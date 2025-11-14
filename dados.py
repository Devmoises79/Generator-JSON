import json

nome = input("Nome: ")
idade = input("Idade: ")
cidade = input("Cidade: ")

dados = {
    "nome": nome,
    "idade": idade,
    "cidade": cidade
}

json_output = json.dumps(dados, ensure_ascii=False, indent=4)

with open("dados.json", "w", encoding="utf-8") as arquivo:
    arquivo.write(json_output)

print("\nJSON gerado:")
print(json_output)
