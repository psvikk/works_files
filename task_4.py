alphabet_lower = 'абвгдеёжзиклмнопрстуфхцчшщъыьэюя'
alphabet_upper = alphabet_lower.upper()
shift = 3

def encrypt(text):
    result = ''
    for char in text:
        if char.isalpha():
            alphabet = alphabet_upper if char.isupper() else alphabet_lower
            pos = alphabet.index(char)
            new_pos = (pos + shift) % 26
            result += alphabet[new_pos]
        else:
            result += char
    return result

def decrypt(text):
    result = ''
    for char in text:
        if char.isalpha():
            alphabet = alphabet_upper if char.isupper() else alphabet_lower
            pos = alphabet.index(char)
            new_pos = (pos - shift) % 26
            result += alphabet[new_pos]
        else:
            result += char
    return result

try:
    with open('secret.txt', 'r', encoding='utf-8') as src:
        original_text = src.read()

    encrypted_text = encrypt(original_text)

    with open('encrypted.txt', 'w', encoding='utf-8') as dst:
        dst.write(encrypted_text)
except Exception as e:
    print(f"Ошибка при шифровании: {e}")

try:
    with open('encrypted.txt', 'r', encoding='utf-8') as src:
        cipher_text = src.read()

    decrypted_text = decrypt(cipher_text)

    with open('decrypted.txt', 'w', encoding='utf-8') as dst:
        dst.write(decrypted_text)
except Exception as e:
    print(f"Ошибка при дешифрации: {e}")