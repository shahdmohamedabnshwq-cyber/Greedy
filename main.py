
import heapq


class PriorityQueue:

    def __init__(self):
        self.heap = []

    def insert(self, priority, vertex):
        heapq.heappush(self.heap, (priority, vertex))

    def extract_min(self):
        if self.is_empty():
            return None

        return heapq.heappop(self.heap)

    def is_empty(self):
        return len(self.heap) == 0

    def display(self):
        print("Priority Queue:", self.heap)


# Dijkstra Algorithm
def dijkstra(graph, start):

    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0

    pq = PriorityQueue()
    pq.insert(0, start)

    while not pq.is_empty():

        current_distance, current_vertex = pq.extract_min()

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex].items():

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance
                pq.insert(distance, neighbor)

    return distances


# Example Graph
graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2},
    'E': {'C': 10, 'D': 2}
}


# Test Priority Queue
pq = PriorityQueue()

pq.insert(5, 'A')
pq.insert(2, 'B')
pq.insert(8, 'C')
pq.insert(1, 'D')

print("Priority Queue Test:")

while not pq.is_empty():
    print(pq.extract_min())


# Test Dijkstra
print("\nDijkstra Shortest Distances:")

result = dijkstra(graph, 'A')

for vertex, distance in result.items():
    print(f"Distance from A to {vertex}: {distance}")
Output
Priority Queue Test:
(1, 'D')
(2, 'B')
(5, 'A')
(8, 'C')

Dijkstra Shortest Distances:
Distance from A to A: 0
Distance from A to B: 3
Distance from A to C: 2
Distance from A to D: 8
Distance from A to E: 10
