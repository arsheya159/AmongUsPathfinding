from collections import deque
from itertools import combinations
import csv

# vertices representing the 14 rooms in The Skeld
rooms = {
    "A": "Cafeteria",
    "B": "Weapons",
    "C": "Navigation",
    "D": "O2",
    "E": "Shields",
    "F": "Communications",
    "G": "Storage",
    "H": "Admin",
    "I": "Electrical",
    "J": "Lower Engine",
    "K": "Security",
    "L": "Reactor",
    "M": "Upper Engine",
    "N": "MedBay"
}

vertices = list(rooms.keys())

# walking connections available to both players
crewmate_edges = [
    "AB", "AG", "AH", "AM", "AN",
    "BC", "BD", "BE", "CD", "CE",
    "DE", "EF", "EG", "FG", "GH",
    "GI", "GJ", "IJ", "JK", "JL",
    "JM", "KL", "KM", "LM", "MN"
]

# additional connections introduced by vents
vent_edges = [
    "AC", "AD", "AE", "BH", "CH",
    "DH", "EH", "IK", "IN", "KN"
]

imposter_edges = crewmate_edges + vent_edges

# Construct an adjacency list for an undirected graph
def build_graph(edges):
    graph = {v: [] for v in vertices}

    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    for v in graph:
        graph[v].sort()

    return graph


crewmate_graph = build_graph(crewmate_edges)
imposter_graph = build_graph(imposter_edges)

# Find shortest-path distances from a starting vertex
def bfs(graph, start):
    queue = deque([start])
    distances = {start: 0}
    parents = {start: None}

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                parents[neighbor] = current
                queue.append(neighbor)

    return distances, parents

# Calculate shortest-path distances from every vertex
crew_distances = {}
imp_distances = {}

for v in vertices:
    crew_distances[v], _ = bfs(crewmate_graph, v)
    imp_distances[v], _ = bfs(imposter_graph, v)

# Compare all unordered pairs of vertices
results = []

for u, v in combinations(vertices, 2):
    dc = crew_distances[u][v]
    di = imp_distances[u][v]

    advantage = dc - di
    percentage = (advantage / dc) * 100

    results.append({
        "Start": rooms[u],
        "Destination": rooms[v],
        "Crewmate Distance": dc,
        "Imposter Distance": di,
        "Vent Advantage": advantage,
        "Percentage Vent Advantage": round(percentage, 2)
    })
# verify the computational results
assert len(results) == 91
assert all(r["Vent Advantage"] >= 0 for r in results)
assert all(r["Imposter Distance"] > 0 for r in results)

print("Total vertex pairs:", len(results))

# Export all results to a CSV file
with open("pathfinding_results.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file, fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)

print("\nResults exported to pathfinding_results.csv")

# calculate summary statistics
total_pairs = len(results)

improved_pairs = sum(
    1 for r in results if r["Vent Advantage"] > 0
)

unchanged_pairs = total_pairs - improved_pairs

avg_crew = sum(
    r["Crewmate Distance"] for r in results
) / total_pairs

avg_imp = sum(
    r["Imposter Distance"] for r in results
) / total_pairs

avg_advantage = avg_crew - avg_imp

max_advantage = max(
    r["Vent Advantage"] for r in results
)

overall_reduction = (avg_advantage / avg_crew) * 100

print("\n--- Summary Statistics ---")
print(f"Total pairs: {total_pairs}")
print(f"Improved pairs: {improved_pairs}")
print(f"Unchanged pairs: {unchanged_pairs}")
print(f"Percentage of pairs improved: {improved_pairs / total_pairs * 100:.2f}%")
print(f"Average Crewmate distance: {avg_crew:.4f}")
print(f"Average Imposter distance: {avg_imp:.4f}")
print(f"Average Vent Advantage: {avg_advantage:.4f}")
print(f"Maximum Vent Advantage: {max_advantage}")
print(f"Overall distance reduction: {overall_reduction:.2f}%")

# identify routes with the greatest advantage
print("\nRoutes with maximum Vent Advantage:")

for r in results:
    if r["Vent Advantage"] == max_advantage:
        print(
            f'{r["Start"]} -> {r["Destination"]}: '
            f'{r["Crewmate Distance"]} -> '
            f'{r["Imposter Distance"]} transitions'
        )