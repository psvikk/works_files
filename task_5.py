try:
    with open('words.txt', 'r', encoding='utf-8') as file:
        words = [line.strip() for line in file if line.strip()]
except FileNotFoundError:
    exit()

if not words:
    exit()

sorted_alphabetically = sorted(words)
sorted_by_length = sorted(words, key=len)
sorted_reverse = sorted(words, reverse=True)

with open('sorted_alphabetically.txt', 'w', encoding='utf-8') as file:
    for word in sorted_alphabetically:
        file.write(word + '\n')

with open('sorted_by_length.txt', 'w', encoding='utf-8') as file:
    for word in sorted_by_length:
        file.