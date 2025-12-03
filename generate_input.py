import random

surnames = ["Иванов", "Петров", "Сидоров", "Козлов", "Смирнов", "Кузнецов", "Попов", "Васильев"]
names = ["Александр", "Сергей", "Дмитрий", "Андрей", "Михаил", "Иван", "Алексей"]
patronymics = ["Александрович", "Сергеевич", "Дмитриевич", "Андреевич", "Михайлович", "Иванович"]

file = open("input.txt", "w", encoding="utf-8")
try:
    for i in range(500_000):
        day = random.randint(1, 28)
        month = random.randint(1, 12)
        year = random.randint(2000, 2025)

        surname = random.choice(surnames)
        name = random.choice(names)
        patronymic = random.choice(patronymics)

        request_number = random.randint(1, 10000)

        line = f"{day:02d}.{month:02d}.{year} {surname} {name} {patronymic} {request_number}\n"
        file.write(line)

        if i % 100000 == 0:
            print(f"Сгенерировано {i} строк")
finally:
    file.close()

print("Файл input.txt сгенерирован (500_000 строк)")