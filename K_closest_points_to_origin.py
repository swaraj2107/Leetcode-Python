import heapq

class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []

        for x, y in points:
            d2 = x * x + y * y

            if len(heap) < k:
                heapq.heappush(heap, (-d2, x, y))

            elif -heap[0][0] > d2:
                heapq.heappushpop(heap, (-d2, x, y))
                
        return [[x, y] for _, x, y in heap]
