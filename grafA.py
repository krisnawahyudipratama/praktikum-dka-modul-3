import networkx as nx

# 1. Inisialisasi Graph Undirected
G_eropa = nx.Graph()

# 2. Tambah Edge Berbobot (Weighted Edges)
edges_eropa = [
    ('Oradea', 'Zerind', 71), ('Oradea', 'Sibiu', 151),
    ('Zerind', 'Arad', 75),
    ('Arad', 'Sibiu', 140), ('Arad', 'Timisoara', 118),
    ('Timisoara', 'Lugoj', 111),
    ('Lugoj', 'Mehadia', 70),
    ('Mehadia', 'Drobeta', 75),
    ('Drobeta', 'Craiova', 120),
    ('Craiova', 'Rimnicu Vilcea', 146), ('Craiova', 'Pitesti', 138),
    ('Sibiu', 'Fagaras', 99), ('Sibiu', 'Rimnicu Vilcea', 80),
    ('Rimnicu Vilcea', 'Pitesti', 97),
    ('Fagaras', 'Bucharest', 211),
    ('Pitesti', 'Bucharest', 101),
    ('Bucharest', 'Giurgiu', 90), ('Bucharest', 'Urziceni', 85),
    ('Urziceni', 'Hirsova', 98), ('Urziceni', 'Vaslui', 142),
    ('Hirsova', 'Eforie', 86),
    ('Vaslui', 'Iasi', 92),
    ('Iasi', 'Neamt', 87)
]

G_eropa.add_weighted_edges_from(edges_eropa)

# 3. Mencari Semua Pasangan Shortest Path (All Pairs Shortest Path)
print("--- ALL PAIRS SHORTEST PATH (EROPA) ---")
paths = dict(nx.all_pairs_dijkstra_path(G_eropa))

# Contoh menampilkan jalur dari Arad ke Bucharest
start, end = 'Arad', 'Bucharest'
path_dist = nx.dijkstra_path_length(G_eropa, start, end)
print(f"Jalur terpendek {start} ke {end}: {paths[start][end]}")
print(f"Total Jarak: {path_dist}")