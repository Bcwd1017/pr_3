# ==============================
# 🌟 УМОВНІ КОНСТРУКЦІЇ
# ==============================

# 1. Перевірка паролю
password = "password123"
entered_password = "password123"  # можна змінити для перевірки
if entered_password == password:
    print("Ви увійшли в систему")
else:
    print("Неправильний пароль")

print("-" * 40)

# 2. Визначення днів тижня
day_number = 3  # можна змінювати для перевірки
if day_number == 1:
    print("Понеділок")
elif day_number == 2:
    print("Вівторок")
elif day_number == 3:
    print("Середа")
elif day_number == 4:
    print("Четвер")
elif day_number == 5:
    print("П’ятниця")
elif day_number == 6:
    print("Субота")
elif day_number == 7:
    print("Неділя")
else:
    print("Помилка: номер дня має бути від 1 до 7")

print("-" * 40)


# ==============================
# 🔁 ЦИКЛИ
# ==============================

# 1. Таблиця множення
number = 5
print(f"Таблиця множення для {number}:")
for i in range(1, 11):
    print(f"{number} × {i} = {number * i}")

print("-" * 40)

# 2. Сума чисел
numbers = [2, 4, 6, 8, 10]
sum_numbers = sum(numbers)
print(f"Список чисел: {numbers}")
print(f"Сума чисел: {sum_numbers}")

print("-" * 40)

# 3. Факторіал числа
num = 5
factorial = 1
for i in range(1, num + 1):
    factorial *= i
print(f"Факторіал числа {num} = {factorial}")

print("-" * 40)

# 4. Парні числа від 1 до 50
print("Парні числа від 1 до 50:")
for i in range(1, 51):
    if i % 2 == 0:
        print(i, end=" ")
print("\n" + "-" * 40)

# 5. Пошук простих чисел
print("Прості числа від 2 до 50:")
for n in range(2, 51):
    is_prime = True
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            is_prime = False
            break
    if is_prime:
        print(n, end=" ")
print("\n" + "-" * 40)


# ==============================
# 📋 СПИСКИ
# ==============================

# 1. Робота із списками
numbers_list = [1, 5, 7]
numbers_list.append(10)
numbers_list.append(20)
numbers_list.remove(10)
print("Оновлений список:", numbers_list)

print("-" * 40)

# 2. Знаходження суми
nums = [3, 7, 12, 5]
print("Список:", nums)
print("Сума:", sum(nums))

print("-" * 40)

# 3. Подвійні значення
values = [1, 2, 3, 4]
doubled = [x * 2 for x in values]
print("Подвоєні значення:", doubled)

print("-" * 40)


# ==============================
# 🔸 КОРТЕЖІ
# ==============================

# 1. Робота із кортежами
fruits = ("яблуко", "банан", "апельсин")
print("Елементи кортежу:")
for item in fruits:
    print(item)

print("-" * 40)

# 2. Об'єднання кортежів
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
combined = tuple1 + tuple2
print("Об’єднаний кортеж:", combined)

print("-" * 40)


# ==============================
# 🧭 СЛОВНИКИ
# ==============================

# 1. Робота із словниками
athlete = {
    "ім'я": "Олександр Усик",
    "вік": 37,
    "спорт": "Бокс",
    "команда": "Україна"
}
print("Інформація про спортсмена:")
for key, value in athlete.items():
    print(f"{key}: {value}")

print("-" * 40)

# 2. Оновлення словника
books = {
    "1984": 1949,
    "Майстер і Маргарита": 1967
}
books["Кобзар"] = 1840
print("Оновлений словник книг:")
print(books)

print("-" * 40)

# 3. Пошук значення
countries = {
    "Україна": "Київ",
    "Франція": "Париж",
    "Італія": "Рим",
    "Німеччина": "Берлін"
}
country = "Італія"
if country in countries:
    print(f"Столиця країни {country} — {countries[country]}")
else:
    print("Країни немає у словнику")

print("-" * 40)
