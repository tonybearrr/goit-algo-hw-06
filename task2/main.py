"""DFS vs BFS path finding in Kyiv Metro network"""
from collections import deque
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

def add_line_edges(line, color):
    """Add edges between consecutive stations on a line"""
    for idx in range(len(line) - 1):
        G.add_edge(line[idx], line[idx+1], line=color, color=color)

add_line_edges(red_line, 'red')
add_line_edges(blue_line, 'blue')
add_line_edges(green_line, 'green')

transfers = [
    ("Театральна", "Золоті ворота"),
    ("Хрещатик", "Майдан Незалежності"),
    ("Площа Українських Героїв", "Палац спорту"),
]

for station1, station2 in transfers:
    G.add_edge(station1, station2, line='transfer', color='gray')


def dfs_path(graph, start_station, goal_station):
    """Find path using Depth-First Search"""
    stack = [(start_station, [start_station])]
    visited = set()

    while stack:
        (vertex, path) = stack.pop()

        if vertex in visited:
            continue
        visited.add(vertex)

        if vertex == goal_station:
            return path

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))
    return None


def bfs_path(graph, start_station, goal_station):
    """Find shortest path using Breadth-First Search"""
    queue = deque([(start_station, [start_station])])
    visited = {start_station}

    while queue:
        (vertex, path) = queue.popleft()

        if vertex == goal_station:
            return path

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None


# Test routes
test_routes = [
    ("Нивки", "Позняки"),
    ("Сирець", "Голосіївська"),
    ("Театральна", "Палац спорту"),
    ("Університет", "Дніпро")
]

print("\n" + "=" * 80)
print("ПОРІВНЯННЯ АЛГОРИТМІВ ПОШУКУ ШЛЯХІВ (DFS vs BFS)")
print("=" * 80)

for start, goal in test_routes:
    print(f"\n {'-' * 80}")
    print(f"Маршрут: {start} -> {goal}")
    print(f"{'-' * 80}")

    dfs_result = dfs_path(G, start, goal)
    bfs_result = bfs_path(G, start, goal)

    print(f"\n DFS шлях ({len(dfs_result)} станцій):")
    print(f"  {' -> '.join(dfs_result)}")
    print(f"\n BFS шлях ({len(bfs_result)} станцій):")
    print(f"  {' -> '.join(bfs_result)}")

    if len(dfs_result) == len(bfs_result):
        print("\n Однакова довжина шляху")
    else:
        diff = len(dfs_result) - len(bfs_result)
        print(f"\n BFS знайшов коротший шлях на {abs(diff)} станцій")

print("\n" + "=" * 80)
print("ВИСНОВКИ")
print("=" * 80)
print("""
1. DFS (Depth-First Search):
   - Йде вглиб графа, досліджує один шлях до кінця
   - Може знайти довший шлях, навіть якщо є коротший
   - Використовує стек (LIFO)
   - Швидкість: O(V + E), де V - вершини, E - ребра
   - Пам'ять: O(V) для відвідуваних вершин
   
2. BFS (Breadth-First Search):
   - Досліджує граф пошарово, спочатку ближчі вершини
   - ЗАВЖДИ знаходить найкоротший шлях (за кількістю станцій)
   - Використовує чергу (FIFO)
   - Швидкість: O(V + E) V - вершини, E - ребра
   - Пам'ять: O(V)

3. Чому шляхи різні:
   - DFS обирає першого доступного сусіда і йде вглиб
   - BFS перевіряє всіх сусідів на поточному рівні перед переходом далі
   - Для невагового(weightless) графа (всі ребра рівноцінні) BFS гарантує мінімальну кількість станцій
   - DFS може бути корисним для інших задач (топологічне сортування, пошук циклів)

4. Рекомендація для метро:
   - Використовувати BFS для знаходження найкоротшого шляху за кількістю станцій
   - Для реальної навігації краще використати алгоритм Дейкстри (Task 3) з вагами
""")
print("=" * 80)
