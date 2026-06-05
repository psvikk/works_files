with open('resourse/combined.txt', 'w', encoding='utf-8') as combined:
    for filename in ['file1.txt', 'file2.txt', 'file3.txt']:
        try:
            with open(filename, 'r', encoding='utf-8') as source:
                data = source.read()

            combined.write(data)

            if filename != 'file3.txt':
                combined.write("\n*** *** ***\n\n")
        except FileNotFoundError:
            print(f"Файл {filename} не найден.")
