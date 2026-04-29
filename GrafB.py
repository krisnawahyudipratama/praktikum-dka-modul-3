import networkx as nx

# 1. Inisialisasi Graph Undirected
G_jawa = nx.Graph()

# 2. Tambah Edge Berbobot sesuai gambar
edges_jawa = [
    ('Jakarta', 'Bandung', 270), ('Jakarta', 'Cirebon', 327),
    ('Bandung', 'Cirebon', 120), ('Bandung', 'Yogyakarta', 373),
    ('Cirebon', 'Semarang', 305), ('Cirebon', 'Yogyakarta', 210),
    ('Yogyakarta', 'Semarang', 109), ('Yogyakarta', 'Surakarta', 60),
    ('Semarang', 'Surakarta', 97), ('Semarang', 'Surabaya', 369),
    ('Surakarta', 'Surabaya', 370),
    ('Surabaya', 'Malang', 94)
]

G_jawa.add_weighted_edges_from(edges_jawa)

# 3. Mencari Semua Pasangan Shortest Path
print("\n--- ALL PAIRS SHORTEST PATH (PULAU JAWA) ---")
all_paths_jawa = dict(nx.all_pairs_dijkstra_path(G_jawa))

# Contoh menampilkan jalur dari Jakarta ke Surabaya
start_j, end_j = 'Jakarta', 'Surabaya'
path_dist_j = nx.dijkstra_path_length(G_jawa, start_j, end_j)
print(f"Jalur terpendek {start_j} ke {end_j}: {all_paths_jawa[start_j][end_j]}")
print(f"Total Jarak: {path_dist_j}")