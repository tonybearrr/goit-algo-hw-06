"""Kyiv Metro network graph"""
import networkx as nx
import matplotlib.pyplot as plt

G = nx.Graph()

red_line = [
    "Нивки", 
    "Берестейська", "Шулявська", "Політехнічний інститут",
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
        G.add_edge(line[idx], line[idx+1],
                   line=color,
                   color=color)

add_line_edges(red_line, 'red')
add_line_edges(blue_line, 'blue')
add_line_edges(green_line, 'green')

transfers = [
    ("Театральна", "Золоті ворота"),  # M1 <-> M3
    ("Хрещатик", "Майдан Незалежності"),  # M1 <-> M2
    ("Площа Українських Героїв", "Палац спорту"),  # M2 <-> M3
]

for station1, station2 in transfers:
    G.add_edge(station1, station2,
               line='transfer',
               color='gray',
               style='dashed')

transfer_stations = set()
for s1, s2 in transfers:
    transfer_stations.add(s1)
    transfer_stations.add(s2)

print("\n" + "=" * 70)
print("АНАЛІЗ МЕТРОПОЛІТЕНУ КИЄВА")
print("=" * 70)

print("\n1. Основні характеристики:")
print("-" * 70)
print(f"   Всього вершин (vertices): {G.number_of_nodes()}")
print(f"   Всього ребер (edges): {G.number_of_edges()}")
print(f"   Звʼязаний граф: {nx.is_connected(G)}")

degrees = dict(G.degree())
degree_values = list(degrees.values())
print("\n2. Аналіз ступенів вершин:")
print("-" * 70)
print(f"   Середня ступінь вершин: {sum(degree_values) / len(degree_values):.0f}")
print(f"   Мінімальна ступінь: {min(degree_values)}")
print(f"   Максимальна ступінь: {max(degree_values)}")

print("\n3. Аналіз ліній:")
print("-" * 70)
print(f"   Червона лінія (M1): {len(red_line)} станцій")
print(f"   Синня лінія (M2): {len(blue_line)} станцій")
print(f"   Зелена лінія (M3): {len(green_line)} станцій")
print(f"   Станції пересадки: {len(transfer_stations)}")

print("\n" + "=" * 70)


pos = {
    # Red Line (M1)
    "Нивки": (4.5, 8),
    "Берестейська": (6, 7),
    "Шулявська": (7.5, 6),
    "Політехнічний інститут": (9, 5),
    "Вокзальна": (10.5, 5),
    "Університет": (12, 5),
    "Театральна": (13, 5),
    "Хрещатик": (15, 5),
    "Арсенальна": (16.5, 4.5),
    "Дніпро": (18, 4),
    "Гідропарк": (19.5, 4),
    "Лівобережна": (21, 4),

    # Blue Line (M2)
    "Героїв Дніпра": (14.5, 13),
    "Мінська": (14.5, 12),
    "Оболонь": (14.5, 11),
    "Почайна": (14.5, 10),
    "Тараса Шевченка": (14.5, 9),
    "Контрактова площа": (14.5, 8),
    "Поштова площа": (14.5, 7),
    "Майдан Незалежності": (14.5, 6),
    "Площа Українських Героїв": (13.5, 3),
    "Олімпійська": (13.5, 1.5),
    "Палац «Україна»": (13.5, 0),
    "Либідська": (12.5, -1.5),
    "Деміївська": (11.5, -2),
    "Голосіївська": (10.5, -2),

    # Green Line (M3)
    "Сирець": (10, 10),
    "Дорогожичі": (11, 9),
    "Лук'янівська": (12, 8),
    "Золоті ворота": (13, 6),
    "Палац спорту": (14.5, 4),
    "Кловська": (15.5, 3),
    "Печерська": (16, 2),
    "Звіринецька": (16.5, 1),
    "Видубичі": (17, 0),
    "Славутич": (18, -0.5),
    "Осокорки": (19, -1),
    "Позняки": (20, -1.5),
}


plt.figure(figsize=(14, 10))

edges_red = [(u, v) for u, v, d in G.edges(data=True) if d.get('color') == 'red']
edges_blue = [(u, v) for u, v, d in G.edges(data=True) if d.get('color') == 'blue']
edges_green = [(u, v) for u, v, d in G.edges(data=True) if d.get('color') == 'green']
edges_transfer = [(u, v) for u, v, d in G.edges(data=True) if d.get('color') == 'gray']

nx.draw_networkx_edges(G, pos, edges_red, edge_color='red', width=2, alpha=0.8)
nx.draw_networkx_edges(G, pos, edges_blue, edge_color='blue', width=2, alpha=0.8)
nx.draw_networkx_edges(G, pos, edges_green, edge_color='green', width=2, alpha=0.8)
nx.draw_networkx_edges(G, pos, edges_transfer, edge_color='gray', width=1,
                        style='dashed', alpha=0.6)

transfer_stations = set()
for s1, s2 in transfers:
    transfer_stations.add(s1)
    transfer_stations.add(s2)

regular_stations = [n for n in G.nodes() if n not in transfer_stations]

nx.draw_networkx_nodes(G, pos, nodelist=regular_stations,
                        node_color='white', node_size=500,
                        edgecolors='lightgray', linewidths=1)
nx.draw_networkx_nodes(G, pos, nodelist=list(transfer_stations),
                        node_color='yellow', node_size=600,
                        edgecolors='white', linewidths=2.5)

regular_labels = {n: n for n in regular_stations}
transfer_labels = {n: n for n in transfer_stations}

nx.draw_networkx_labels(G, pos, labels=regular_labels, font_size=8, font_family='sans-serif')
nx.draw_networkx_labels(G, pos, labels=transfer_labels, font_size=8, font_family='sans-serif', font_weight='bold')

plt.title("Київський метрополітен (Скорочений варіант)", fontsize=18, fontweight='bold')
plt.axis('off')
plt.tight_layout()
plt.show()
