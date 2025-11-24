from itertools import combinations

ITEMS = [
    ('r', 'Винтовка (rifle)',     3, 25),
    ('p', 'Пистолет (pistol)',    2, 15),
    ('a', 'Боекомплект (ammo)',   2, 15),
    ('m', 'Аптечка (medkit)',     2, 20),
    ('i', 'Ингалятор (inhaler)',  1, 5),
    ('k', 'Нож (knife)',          1, 15),
    ('x', 'Топор (axe)',          3, 20),
    ('t', 'Оберег (talisman)',    1, 25),
    ('f', 'Фляжка (flask)',       1, 15),
    ('d', 'Антидот (antidot)',    1, 10),
    ('s', 'Еда (supplies)',       2, 20),
    ('c', 'Арбалет (crossbow)',   2, 20)
]

INVENTORY_ROWS = 3
INVENTORY_COLS = 3
CAPACITY = INVENTORY_ROWS * INVENTORY_COLS  # 9 ячеек
START_POINTS = 15

TOTAL_ALL = sum(item[3] for item in ITEMS)

# Инициализация лучших результатов
best_combo = None
best_score = -float('inf')

# Полный перебор всех подмножеств предметов
n = len(ITEMS)
for r in range(n + 1):
    for combo in combinations(range(n), r):
        size = sum(ITEMS[i][2] for i in combo)
        if size > CAPACITY:
            continue

        taken_points = sum(ITEMS[i][3] for i in combo)
        final_score = START_POINTS + 2 * taken_points - TOTAL_ALL

        if final_score > 0 and final_score > best_score:
            best_score = final_score
            best_combo = combo

# Формирование инвентаря
cells = []
for i in best_combo:
    symbol = ITEMS[i][0]
    count = ITEMS[i][2]
    cells.extend([symbol] * count)
cells += ['.'] * (CAPACITY - len(cells))

# Разбиение на строки
rows = [cells[i:i + INVENTORY_COLS] for i in range(0, CAPACITY, INVENTORY_COLS)]

print("Выбранные предметы:")
for i in best_combo:
    sym, name, sz, pts = ITEMS[i]
    print(f"  [{sym}] {name} — {sz} яч., {pts} очков")

print("\nИнвентарь (3×3):")
for row in rows:
    print(' '.join(f'[{cell}]' for cell in row))

print(f"\nИтоговые очки выживания: {best_score}")