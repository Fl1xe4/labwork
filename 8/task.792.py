from collections import Counter
from pathlib import Path
import re

filename = input("File name: ")
filename = Path(__file__).parent / filename

with open(filename, encoding="utf-8") as file:
    text = file.read().lower()

counts = Counter(re.findall(r"\b\w+\b", text))

for word in sorted(counts, key=lambda word: (-counts[word], word)):
    print(word)
