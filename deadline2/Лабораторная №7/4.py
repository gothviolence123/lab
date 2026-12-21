call_counter = 0

def increment_counter() -> None:
    """Увеличивает значение глобальной переменной call_counter на единицу."""
    global call_counter
    call_counter = call_counter + 1

increment_counter()
increment_counter()
increment_counter()
increment_counter()
print(call_counter)
