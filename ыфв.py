import random
from datetime import datetime, timedelta

surnames = ["Иванов", "Петров", "Сидоров", "Смирнов", "Кузнецов", "Попов", "Васильев", "Михайлов", "Новиков", "Федоров",
            "Морозов", "Волков", "Алексеев", "Лебедев", "Власова"]
male_names = ["Александр", "Сергей", "Дмитрий", "Андрей", "Алексей", "Иван", "Максим", "Евгений", "Михаил", "Владимир"]
female_names = ["Анна", "Мария", "Елена", "Ольга", "Наталья", "Ирина", "Светлана", "Татьяна", "Екатерина", "Юлия"]

lines = []
for _ in range(1000):
    year = random.randint(1960, 2024)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    date = f"{day:02d}.{month:02d}.{year}"

    surname = random.choice(surnames)
    is_male = random.choice([True, False])

    if is_male:
        name = random.choice(male_names)
        patronymics = ["Александрович", "Сергеевич", "Дмитриевич", "Андреевич", "Алексеевич", "Иванович", "Максимович",
                       "Евгеньевич", "Михайлович", "Владимирович"]
        patronymic = random.choice(patronymics)
    else:
        name = random.choice(female_names)
        patronymics = ["Александровна", "Сергеевна", "Дмитриевна", "Андреевна", "Алексеевна", "Ивановна", "Максимовна",
                       "Евгеньевна", "Михайловна", "Владимировна"]
        patronymic = random.choice(patronymics)

    if random.random() < 0.05:
        surname = "Власова"
        name = "Алла"
        patronymic = "Дмитриевна"

    number = random.randint(1, 5000)
    lines.append(f"{date} {surname} {name} {patronymic} {number}")

with open("data.txt", "w", encoding="utf-8") as f:
    for line in lines:
        f.write(line + "\n")