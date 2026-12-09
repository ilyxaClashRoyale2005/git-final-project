import random

def generate_name():
    first_names = ["Скайрес", "Ланая", "Ларго", "Юрнеро", "Баланар", "Сплии", "Спун", "Сквии"]
    last_names = ["Дикий", "Теневой", "Штормовой", "Светлый", "Птица", "Огненный", "Лесной", "Храбрый"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"

