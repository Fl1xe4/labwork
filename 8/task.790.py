from pathlib import Path

filename = input("File name: ")
filename = Path(__file__).parent / filename
results = {}

with open(filename, encoding="utf-8") as file:
    for line in file:
        name, count = line.split()
        results[name] = results.get(name, 0) + int(count)

for name in sorted(results):
    print(name, results[name])
