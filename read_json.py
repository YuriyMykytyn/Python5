import json

with open("people.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print("Вміст JSON файлу:")
for surname, info in data.items():
    name, patronymic, year = info
    print(f"{surname} {name} {patronymic}, {year} р.н.")
