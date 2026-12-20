from pathlib import Path
filename = input("File name: ")
filename = Path(__file__).parent / filename
with open(filename, encoding="utf-8") as file:
    print(sum(map(int, file.read().split())))
