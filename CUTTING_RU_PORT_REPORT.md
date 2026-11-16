# CUTTING_RU_PORT_REPORT — Farmer's Cutting: Regions Unexplored → Culinary Compendium (2026-11-16)

## Исходные данные (факты, с путями)
- Upstream: Joshcraft2002/farmers-cutting, модуль `regions_unexplored/neoforge/data/fcru/recipe/` — **196** cutting-рецептов (fcru, FC 1.0.1). Клон: `.agent-sandbox/fc-ru-port-20261116/upstream-fc/`. Лицензия: **MIT** (LICENSE upstream).
- Regions Unexplored (наш рантайм): `RU-official/regions-unexplored-0.7.0+beta4-neoforge-26.1+fleet.1.jar` (**0.7.0+beta4**,835 blockstates — источник registry-IDs).
- Farmer's Delight (CC-рантайм): `culinary-compendium/run/mods/FarmersDelight-Neoforged-MC26.1.2-FD1.3.4-2.jar` (**FD1.3.4-2** = версия нашего FD-порта worktrees/farmersdelight-26.1.2 `mod_version=1.3.4-2`).
  (Отдельно в pack-libs лежит другой билд `farmersdelight-1.3.3-fix7-26.1.2.jar` — его используют другие моды пачки; формат cutting сверен с нашим FD-деревом/рантайм-джаром.)

## Формат (26.x)
Эталон: `worktrees/farmersdelight-26.1.2/.../recipe/integration/silentgear/cutting/*.json`:
`type=farmersdelight:cutting`, `ingredients:[{item:"ns:id"}]` (объекты — CuttingBoardRecipe.CODEC берёт `Ingredient.CODEC`; строковый shorthand ванильного crafting здесь НЕ применялся), `tool` = Ingredient (тег), `result:[{item:{id,count}}]`, `sound` где был.
⚠ Апстримский `tool: {type: farmersdelight:item_ability, ...}` в FD26-коде **непарсиим** (tool поле = Ingredient) — замена обязательна.

## Tool-mapping (исправлено координатором)
| апстрим action/tag | было (агент) | стало (финал) | кол-во |
|---|---|---|---|
| `item_ability/axe_strip` | #minecraft:axes | #minecraft:axes ✓ | 52 |
| `item_ability/axe_dig` | ~~#c:tools/knives~~ | **#minecraft:axes** (исправлено) | 88 |
| `tag c:tools/knife` (default) | ~~#c:tools/knives~~ (несуществующий тег!) | **#c:tools/knife** (tag из FD-jar: `data/c/tags/item/tools/knife.json`) | 56 |

## Перенесено: 187 из 196
`src/main/resources/data/culinary_compendium/recipe/cutting/regions_unexplored/*.json` — все с `neoforge:conditions [mod_loaded regions_unexplored, farmersdelight]`.

### Пропущено (9) — отсутствуют в RU 0.7.0+beta4, без случайных подмен
| Рецепт | Причина |
|---|---|
| mauve_door / mauve_hanging_sign / mauve_log / mauve_sign / mauve_trapdoor / mauve_wood | Порода `mauve_*` в beta4 отсутствует полностью (проверено по835 blockstates + items) |
| dead_steppe_shrub, small_desert_shrub | Нет в beta4 (есть только `steppe_shrub`; без доказательства переименования подмена запрещена) |
| small_oak_wood | Нет в beta4 (есть только `small_oak_log` c СОБСТВЕННЫМ рецептом small_oak_log.json → дубль) |

### Переименование (1)
- `cactus_flower.json`: input `regions_unexplored:cactus_flower` → **`regions_unexplored:saguaro_cactus_flower`** (в beta4 существо только это имя; выход magenta_dye сохранён).

## Автопроверка (validate_recipes.py, запуск: `python3 validate_recipes.py`, exit=0)
- JSON парсится:0 битых; дубликаты recipe-id: **0** (включая существующие рецепты CC:198 файлов →0 дублей).
- Все `regions_unexplored:*` ingredient/result ID против блок-statemap+items нашего beta4-jar: **0 отсутствующих**.
- Каждый рецепт имеет `neoforge:conditions/mod_loaded`: **0 нарушений**.
- Вывод: `Рецептов: 187 | дубликат id: 0 | битый json: 0 | Registry/conditions ошибок: 0 | OK`

## Что НЕ делалось (по договорённости ТЗ)
- Gradle build и runtime QA — выполняет отдельный агент (не заявляются).
- Farmer's Cutting для BWG/BOP — не трогались (BWG=WAIT, BOP=OPTIONAL).
- Существующие рецепты Culinary Compendium — не изменялись (git show 419b797..9be9f9f затрагивает только модуль+скрипт+отчёт).

## Коммиты
- `419b797` baseline (repo создан координатором: дерево было без git).
- `9be9f9f` первичный перенос (агент).
- текущий: фиксы tool-mapping/тега/пропусков + validate_recipes.py (registry-сверка) + отчёт.
