word = input('Введите слово: ')

with open('text.txt', 'r', encoding='utf-8') as f:
    lines_with_word = []
    total_count = 0

    for num, line in enumerate(f, start=1):
        words = line.split()
        count_here = words.count(word)

        if count_here > 0:
            lines_with_word.append(num)
            total_count += count_here

print(f'Найдено: {len(lines_with_word)} строк.')
print(f'Всего: {total_count}.')
print(f'Строки: {lines_with_word}')