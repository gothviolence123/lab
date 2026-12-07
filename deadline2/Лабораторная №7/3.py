from typing import List, Dict, Union

def calc_avg(numbers: List[Union[int, float]]) -> float:
    """Вычисляет среднее арифметическое чисел в списке.

    Args:
        numbers: Список целых или дробных чисел.

    Returns:
        Среднее значение элементов списка (или 0.0, если список пустой).
    """
    if not numbers:
        return 0.0
        
    return sum(numbers) / len(numbers)

def fmt_fio(parts: List[str], capitalize: bool = True) -> str:
    """Формирует единую строку ФИО из списка отдельных слов.

    Args:
        parts: Список строк, содержащий фамилию, имя и отчество.
        capitalize: Флаг, определяющий перевод первых букв слов в верхний регистр.

    Returns:
        Отформатированная строка с полным именем.
    """
    fio = " ".join(parts)
    
    if capitalize:
        return fio.title()
        
    return fio

def filter_scores(data_dict: Dict[str, Union[int, float]], min_value: Union[int, float]) -> Dict[str, Union[int, float]]:
    """Отбирает из словаря предметы с оценкой не ниже заданного порога.

    Args:
        data_dict: Словарь, где ключ — название предмета, а значение — оценка.
        min_value: Минимальное пороговое значение для фильтрации.

    Returns:
        Новый словарь, содержащий только подходящие пары предмет-оценка.
    """
    result = {}
    
    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value
            
    return result

# Примеры использования
print(calc_avg([15, 25, 35, 45]))

print(fmt_fio(["смирнов", "алексей", "николаевич"]))
print(fmt_fio(["волкова", "елена", "андреевна"], capitalize=False))

grades = {"physics": 85, "biology": 94, "chemistry": 76, "informatics": 98}
print(filter_scores(grades, 85))
