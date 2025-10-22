def load_recipes(filename):
    cook_book = {}

    with open(filename, 'r', encoding='utf-8') as file:
        while True:
            # Название блюда
            dish_name = file.readline().strip()
            if not dish_name:
                break

            # Количество ингредиентов
            num_ingredients = int(file.readline().strip())

            # Список ингредиентов
            ingredients = []
            for _ in range(num_ingredients):
                line = file.readline().strip()
                ingredient_name, quantity, measure = [part.strip() for part in line.split('|')]
                ingredients.append({
                    'ingredient_name': ingredient_name,
                    'quantity': int(quantity),
                    'measure': measure
                })

            # Добавляю блюдо
            cook_book[dish_name] = ingredients

    return cook_book

def get_shop_list_by_dishes(dishes, person_count, cook_book):
    shop_list = {} # Пустой словарь для списка покупок

    for dish in dishes:
        if dish not in cook_book:
            print(f"Блюдо '{dish}' не найдено в кулинарной книге!") # Уведомление
            continue # Пропускаю это блюдо и перехожу к следющему

        for ingredient in cook_book[dish]: # Перебираем ингредиенты
            name = ingredient['ingredient_name']
            quantity = ingredient['quantity'] * person_count
            measure = ingredient['measure']

            if name in shop_list: # Если ингредиент уже есть списке покупок
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {'measure': measure, 'quantity': quantity}

    return shop_list

# Использование функции
cook_book = load_recipes('/Users/andrey/Desktop/файлы/recipes.txt')
result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2, cook_book)
print(cook_book)

# 50-ую строчку добавил для проверки, так как не понял в задании она нужна или нет) 