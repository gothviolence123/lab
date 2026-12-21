import time
from functools import wraps


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_time = time.perf_counter() - start_time
        print(f"Время выполнения функции {func.__name__}: {elapsed_time:.4f} сек")
        return result

    return wrapper


@timer
def slow_func():
    for _ in range(1000000):
        pass


if __name__ == "__main__":
    slow_func()
