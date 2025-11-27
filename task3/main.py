"""Dijkstra's algorithm for shortest weighted paths in Kyiv Metro network"""
import networkx as nx

G = nx.Graph()

red_line = [
    "Нивки", "Берестейська", "Шулявська", "Політехнічний інститут",
    "Вокзальна", "Університет", "Театральна", "Хрещатик",
    "Арсенальна", "Дніпро", "Гідропарк", "Лівобережна"
]

blue_line = [
    "Героїв Дніпра", "Мінська", "Оболонь", "Почайна",
    "Тараса Шевченка", "Контрактова площа", "Поштова площа",
    "Майдан Незалежності", "Площа Українських Героїв", "Олімпійська",
    "Палац «Україна»", "Либідська", "Деміївська", "Голосіївська"
]

green_line = [
    "Сирець", "Дорогожичі", "Лук'янівська", "Золоті ворота",
    "Палац спорту", "Кловська", "Печерська", "Звіринецька",
    "Видубичі", "Славутич", "Осокорки", "Позняки"
]

def add_line_edges_weighted(line, color, travel_times=None):
    """Add weighted edges (travel time in minutes) between consecutive stations"""
    if travel_times is None:
        travel_times = [2] * (len(line) - 1)

    for idx in range(len(line) - 1):
        G.add_edge(line[idx], line[idx+1],
                   weight=travel_times[idx],
                   line=color,
                   color=color)

red_times = [3, 3, 2, 4, 2, 5, 2, 2, 2, 3, 3]
add_line_edges_weighted(red_line, 'red', travel_times=red_times)

blue_times = [2, 2, 2, 7, 2, 2, 2, 3, 2, 2, 4, 6, 2]
add_line_edges_weighted(blue_line, 'blue', travel_times=blue_times)

green_times = [2, 2, 6, 3, 2, 2, 3, 2, 5, 2, 2]
add_line_edges_weighted(green_line, 'green', travel_times=green_times)

transfers = [
    ("Театральна", "Золоті ворота", 3),
    ("Хрещатик", "Майдан Незалежності", 10),
    ("Площа Українських Героїв", "Палац спорту", 5),
]

for station1, station2, transfer_time in transfers:
    G.add_edge(station1, station2,
               weight=transfer_time,
               line='transfer',
               color='gray')

print("\n" + "=" * 80)
print("АЛГОРИТМ ДЕЙКСТРИ - НАЙКОРОТШІ ШЛЯХИ (за часом)")
print("=" * 80)

# Приклади маршрутів
test_routes = [
    ("Нивки", "Позняки"),
    ("Сирець", "Голосіївська"),
    ("Театральна", "Палац спорту"),
    ("Університет", "Дніпро"),
]

print("\nПриклади маршрутів:")
print("-" * 80)

for start, goal in test_routes:
    try:
        path = nx.dijkstra_path(G, start, goal, weight='weight')
        length = nx.dijkstra_path_length(G, start, goal, weight='weight')

        print(f"\n{start} -> {goal}")
        print(f"  Шлях: {' -> '.join(path)}")
        print(f"  Станцій: {len(path)}")
        print(f"  Час: {length:.0f} хв")
    except nx.NetworkXNoPath:
        print(f"\n{start} -> {goal}: шлях не знайдено")

print("\n" + "=" * 80)
print("МАТРИЦЯ НАЙКОРОТШИХ ВІДСТАНЕЙ (вибірка)")
print("=" * 80)

key_stations = ["Нивки", "Університет", "Хрещатик", "Майдан Незалежності", 
                "Палац спорту", "Позняки", "Голосіївська", "Сирець"]

print(f"\n{'Від / До':<12}", end="")
for station in key_stations[:5]:
    print(f"{station[:12]:>15}", end="")
print()
print("-" * 85)

for start_station in key_stations[:8]:
    print(f"{start_station[:12]:<15}", end="")
    for end_station in key_stations[:5]:
        if start_station == end_station:
            print(f"{'—':>13}", end="")
        else:
            length = nx.dijkstra_path_length(G, start_station, end_station, weight='weight')
            print(f"{length:>13.0f}", end="")
    print()

print("\n" + "=" * 80)
print("АНАЛІЗ АЛГОРИТМУ ДЕЙКСТРИ")
print("=" * 80)
print("""
1. Принцип роботи:
   - Алгоритм Дейкстри знаходить найкоротший шлях у вагованому (weighted) графі
   - Використовує жадібний підхід: завжди обирає вершину з мінімальною відстанню
   - Працює тільки для невід'ємних ваг (час/відстань завжди > 0)

3. Відмінності від BFS:
   - BFS: мінімальна кількість ребер (станцій)
   - Дейкстра: мінімальна сума ваг (час/відстань)

4. Використані ваги:
   - Між станціями: 2-7 хв (залежно від відстані)
   - Пересадка Театральна-Золоті ворота: 3 хв (швидка пересадка)
   - Пересадка Площа Українських Героїв-Палац спорту: 5 хв (довгий перехід)
   - Пересадка Хрещатик-Майдан: 10 хв (найдовша пересадка в системі)

5. Застосування для метро:
   - Найточніший алгоритм для планування маршруту
   - Враховує реальний час у дорозі
   - Можна додати ваги для: часу очікування, завантаженості, доступності
""")
print("=" * 80)
