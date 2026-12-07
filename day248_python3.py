import json

with open("config.json", "r") as file:
    settings = json.load(file)

for key, value in settings.items():
    print(key, ":", value)
