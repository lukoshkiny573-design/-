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



# Использование функции
cook_book = load_recipes('/Users/andrey/Desktop/файлы/recipes.txt')
print(cook_book)