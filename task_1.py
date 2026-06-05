with open('input.txt', 'r', encoding='utf-8') as file:
    lines_count = 0
    words_count = 0

    for line in file:
        lines_count += 1

        words_in_line = line.split()
        words_count += len(words_in_line)

result = f'Количество строк: {lines_count}\n'
result += f'Количество слов: {words_count}'

with open('statistics.txt', 'w', encoding='utf-8') as output_file:
    output_file.write(result)