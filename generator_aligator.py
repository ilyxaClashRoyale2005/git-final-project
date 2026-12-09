import random

def generate_name():
    first_names = ["Скайрес", "Ланая", "Ларго", "Юрнеро", "Баланар", "Сплии", "Спун", "Сквии"]
    last_names = ["Дикий", "Теневой", "Штормовой", "Светлый", "Птица", "Огненный", "Лесной", "Храбрый"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

def roll_dice(sides=6):
    return random.randint(1, sides)

def assign_stats():
    stat_names = ["Сила", "Ловкость", "Интеллект", "Мудрость", "Харизма"]
    stats = {}
    for stat in stat_names:
        stats[stat] = sum(roll_dice(6) for _ in range(3))
    return stats

def generate_race():
    races = ["Человек", "Эльф", "Дварф", "Полурослик", "Тифлинг", "Драконорожденный", "Гном", "Полуорк"]
    return random.choice(races)


def generate_class():
    classes = ["Воин", "Маг", "Плут", "Жрец", "Следопыт", "Паладин", "Бард", "Варвар"]
    return random.choice(classes)