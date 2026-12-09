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

def calculate_modifier(stat_value):
    return (stat_value - 10) // 2

def generate_backstory():
    beginnings = [
        "Вырос в глухом лесу среди отшельников и",
        "Сбежал из богатой дворянской семьи и",
        "Потерял память после пьянки и",
        "Всю жизнь провел дома и",
        "Был обычным деревенским, но однажды"
    ]
    endings = [
        "отправился на поиски утраченного семейного артефакта.",
        "поклялся отомстить гильдии наемников.",
        "теперь странствует по миру в поисках легкой наживы.",
        "ищет способ снять древнее проклятие со своего рода.",
        "мечтает прославиться на весь континент."
    ]
    return f"{random.choice(beginnings)} {random.choice(endings)}"

def format_character_card(name, race, char_class, stats, backstory):
    lines = [
        "=" * 45,
        f"ИМЯ:   {name}",
        f"РАСА:  {race}",
        f"КЛАСС: {char_class}",
        "-" * 45,
        "ХАРАКТЕРИСТИКИ:"
    ]
    for stat, value in stats.items():
        mod = calculate_modifier(value)
        mod_str = f"+{mod}" if mod >= 0 else str(mod)
        lines.append(f"  • {stat:<14}: {value:>2} ({mod_str})")

    lines.extend([
        "-" * 45,
        "ИСТОРИЯ:",
        f"  {backstory}",
        "=" * 45
    ])
    return "\n".join(lines)

def main():
    name = generate_name()
    race = generate_race()
    char_class = generate_class()
    stats = assign_stats()
    backstory = generate_backstory()
    print(format_character_card(name, race, char_class, stats, backstory))

if __name__ == "__main__":
    main()