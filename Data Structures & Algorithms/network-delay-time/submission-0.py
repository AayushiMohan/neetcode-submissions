import heapq
from collections import defaultdict

class Solution:
    def networkDelayTime(self, times, n, k):
        graph = defaultdict(list)

        # Build adjacency list
        for u, v, w in times:
            graph[u].append((v, w))

        # Min heap: (time, node)
        minHeap = [(0, k)]

        # Shortest distance from source to each node
        dist = {}

        while minHeap:
            time, node = heapq.heappop(minHeap)

            if node in dist:
                continue

            dist[node] = time

            for neighbor, weight in graph[node]:
                if neighbor not in dist:
                    heapq.heappush(
                        minHeap,
                        (time + weight, neighbor)
                    )

        # Check if all nodes received the signal
        if len(dist) != n:
            return -1

        return max(dist.values())