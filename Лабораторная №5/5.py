import random
import string

def generate_random_string(length: int) -> str:
    """Генерирует случайную строку из букв ASCII и цифр."""
    characters = string.ascii_letters + string.digits + string.punctuation + ' '
    random_string = ''.join(random.choice(characters) for i in range(length))
    return random_string

msg = input("Введите исходный текст -> ")
cnt = int(input("Укажите количество случайных символов n -> "))

secret = "".join([symbol + generate_random_string(cnt) for symbol in msg])
print("Зашифрованный текст:", secret)