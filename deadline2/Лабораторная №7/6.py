from typing import List, Any

def find_common_elements(list1: List[Any], list2: List[Any]) -> List[Any]:
    """Возвращает список уникальных элементов, присутствующих в обоих списках.

    Args:
        list1: Первый исходный список.
        list2: Второй исходный список.

    Returns:
        Список общих элементов без повторений.
    """
    shared = []
    for elem in list1:
        if elem in list2 and elem not in shared:
            shared.append(elem)
    return shared

first_arr = [10, 20, 30, 40, 40]
second_arr = [30, 40, 50, 60, 30]
res_list = find_common_elements(first_arr, second_arr)
print(res_list)
