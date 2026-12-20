languages = input().split()

with open("languages.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(languages))

with open("languages.txt", encoding="utf-8") as file:
    print(file.read())
