from random import randint

title = input("Введите название для вашего ларька -> ")
print(f"\n*** CRM система Ларька {title} ***")

counter = {
    "Яблоки": {"max": 25, "current": 12},
    "Бананы": {"max": 20, "current": 10},
    "Арбузы": {"max": 12, "current": 6}
}

store = {
    "Яблоки": {"max": 60, "current": 25},
    "Бананы": {"max": 50, "current": 20},
    "Арбузы": {"max": 35, "current": 12}
}

price = {
    "Яблоки": {"sale_price": 60, "purchase price": 35},
    "Бананы": {"sale_price": 80, "purchase price": 45},
    "Арбузы": {"sale_price": 180, "purchase price": 100}
}

cash = 1200

for current_day in range(1, 11):
    print(f"\n--- ДЕНЬ {current_day} / 10 ---")
    day_profit = 0
    
    for item in price:
        price[item]["sale_price"] = max(15, price[item]["sale_price"] + randint(-8, 12))
        price[item]["purchase price"] = max(10, price[item]["purchase price"] + randint(-5, 8))
    
    while True:
        print(f"\nКасса: {cash} руб.")
        for item in counter:
            c_cur, c_max = counter[item]["current"], counter[item]["max"]
            s_cur, s_max = store[item]["current"], store[item]["max"]
            p_sale, p_buy = price[item]["sale_price"], price[item]["purchase price"]
            print(f"* {item}: прилавок [{c_cur}/{c_max}], склад [{s_cur}/{s_max}] | продажа {p_sale}р / закуп {p_buy}р")
        
        print("\nКоманды:")
        print("1 - Перенести фрукты со склада на прилавок")
        print("2 - Заказать фрукты на склад")
        print("3 - Завершить день и подвести итоги")
        
        op = input("Ваш выбор -> ")
        
        if op == "1":
            name = input("Какой фрукт перенести (Яблоки, Бананы, Арбузы)? ").strip().capitalize()
            if name in counter:
                qty = int(input("Количество -> "))
                free_place = counter[name]["max"] - counter[name]["current"]
                if 0 < qty <= store[name]["current"] and qty <= free_place:
                    store[name]["current"] -= qty
                    counter[name]["current"] += qty
                    print("Перемещено на прилавок.")
                else:
                    print("Ошибка: не хватает товара на складе или места на прилавке.")
            else:
                print("Неверное название товара.")
                
        elif op == "2":
            name = input("Какой фрукт заказать (Яблоки, Бананы, Арбузы)? ").strip().capitalize()
            if name in store:
                qty = int(input("Количество -> "))
                total_cost = qty * price[name]["purchase price"]
                free_place = store[name]["max"] - store[name]["current"]
                if 0 < qty <= free_place and total_cost <= cash:
                    cash -= total_cost
                    store[name]["current"] += qty
                    print(f"Товар закуплен на сумму {total_cost} руб.")
                else:
                    print("Ошибка: недостаточно средств или места на складе.")
            else:
                print("Неверное название товара.")
                
        elif op == "3":
            break
        else:
            print("Неизвестная команда.")

    if randint(1, 5) == 1:
        print("\nВНИМАНИЕ! Ночью Ашот Похититель Арбузов вскрыл замок!")
        ratio = randint(50, 100) / 100
        for item in counter:
            loss = int(counter[item]["current"] * ratio)
            if loss > 0:
                counter[item]["current"] -= loss
                print(f"Украдено с прилавка: {item} - {loss} шт.")

    print("\nОтчёт по продажам за день:")
    for item in counter:
        available = counter[item]["current"]
        if available > 0:
            sold_qty = randint(0, available)
            counter[item]["current"] -= sold_qty
            income = sold_qty * price[item]["sale_price"]
            day_profit += income
            print(f"Продано {item}: {sold_qty} шт. на {income} руб.")
        else:
            print(f"{item}: на прилавке пусто.")
            
    cash += day_profit
    print(f"Выручка за день: {day_profit} руб. Баланс: {cash} руб.")
    
    if cash <= 0:
        print("\nДеньги закончились! Придётся закрыть ларёк и вернуться на арбузные плантации.")
        break
else:
    print("\nПОБЕДА! Прошло 10 дней, полиция поймала Ашота и посадила его на большой срок!")
