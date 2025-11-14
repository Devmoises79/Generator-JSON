import json

Name = input("Name: ")
Age = input("Age: ")
City = input("City: ")

dados = {
    "Name": Name,
    "Age": Age,
    "City": City
}

json_output = json.dumps(dados, ensure_ascii=False, indent=4)

with open("dados.json", "w", encoding="utf-8") as arquivo:
    arquivo.write(json_output)

print("\nJSON:")
print(json_output)
