import json

with open("tmp-all.json") as f:
    data = json.load(f)

print(len(list(data.keys())))

