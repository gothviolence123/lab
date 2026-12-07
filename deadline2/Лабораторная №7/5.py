def format_report(report_title: str, *data: str, **properties: str) -> None:
    """Выводит в консоль структурированный отчет с пунктами данных и свойствами.

    Args:
        report_title: Заголовок отчета.
        *data: Произвольное количество строк с основными пунктами отчета.
        **properties: Произвольное количество метаданных в формате ключ=значение.
    """
    print("--- Отчет:", report_title, "---")
    print("Данные:")
    for point in data:
        print(" -", point)
        
    print("\nСвойства:")
    for prop_name, prop_val in properties.items():
        print(" -", f"{prop_name}: {prop_val}")
    print("-" * 30)

format_report(
    "Недельный отчет",
    "Выполнено задач: 12",
    "Ошибок исправлено: 4",
    author="Яхонтов М.",
    department="Разработка"
)
