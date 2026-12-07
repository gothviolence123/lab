weather = [14, 17, 19, 22, 16, 13, 15, 20, 23, 18, 15, 16, 19, 21]

highest = max(weather)
lowest = min(weather)
mean_t = sum(weather) / len(weather)

warm_days = 0
fahrenheit_list = []

for temp in weather:
    if temp > mean_t:
        warm_days += 1
    f_val = round(temp * 9 / 5 + 32, 1)
    fahrenheit_list.append(f_val)

ordered_weather = weather.copy()
ordered_weather.sort()

print("Температуры:", weather)
print(f"Максимальная: {highest}°C")
print(f"Минимальная: {lowest}°C")
print(f"Средняя: {mean_t:.1f}°C")
print("Дней выше средней:", warm_days)
print("По возрастанию:", ordered_weather)
print("В градусах Фаренгейта:", fahrenheit_list)
