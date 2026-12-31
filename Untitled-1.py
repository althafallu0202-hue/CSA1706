
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

visited = []
queue = ['A']

while queue:
    node = queue.pop(0)

    if node not in visited:
        visited.append(node)
        queue.extend(graph[node])

print("BFS Traversal:", visited)
import networkx as nx
import matplotlib.pyplot as plt

G = nx.DiGraph()

for node in graph:
    for neighbour in graph[node]:
        G.add_edge(node, neighbour)

G.add_nodes_from(graph.keys())

pos = nx.spring_layout(G, seed=10)

nx.draw(G, pos, with_labels=True,
        node_color="skyblue",
        node_size=1500,
        font_size=12,
        arrows=True)

plt.title("BFS and DFS Graph")
plt.show()
