tasks = []

while True:
    print("\n=== Список дел ===")
    print("1 - Показать все задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить задачу как выполненную (удалить)")
    print("4 - Выйти")
    
    action = input("Выберите пункт -> ")
    
    if action == "1":
        if len(tasks) == 0:
            print("Задач пока нет.")
        else:
            print("Ваши задачи:")
            for idx in range(len(tasks)):
                print(f"{idx + 1}. {tasks[idx]}")
                
    elif action == "2":
        title = input("Введите текст задачи -> ")
        tasks.append(title)
        print("Задача успешно добавлена.")
        
    elif action == "3":
        if len(tasks) == 0:
            print("Список пуст, удалять нечего.")
        else:
            print("Ваши задачи:")
            for idx in range(len(tasks)):
                print(f"{idx + 1}. {tasks[idx]}")
            choice = int(input("Какую задачу выполнили? "))
            if 1 <= choice <= len(tasks):
                done_task = tasks[choice - 1]
                del tasks[choice - 1]
                print(f'Задача "{done_task}" удалена!')
            else:
                print("Ошибка: нет задачи с таким номером.")
                
    elif action == "4":
        break
    else:
        print("Неверный выбор, введите от 1 до 4.")
