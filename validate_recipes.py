import json
import os

target_dir = '/root/home/forks/culinary-compendium/src/main/resources/data/culinary_compendium/recipe/cutting/regions_unexplored/'
all_recipes_ids = []

for filename in os.listdir(target_dir):
    if filename.endswith(".json"):
        file_path = os.path.join(target_dir, filename)
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                
            # Проверка recipe_id (в CC имя файла является id)
            recipe_id = filename.replace(".json", "")
            if recipe_id in all_recipes_ids:
                print(f"Дубликат id: {recipe_id}")
            all_recipes_ids.append(recipe_id)
            
        except Exception as e:
            print(f"Ошибка в {filename}: {e}")

print(f"Валидация завершена. Всего рецептов: {len(all_recipes_ids)}")
