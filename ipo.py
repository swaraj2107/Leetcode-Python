import heapq

class Solution:
    def findMaximizedCapital(self, k: int, W: int, profits: List[int], capital: List[int]) -> int:
        projects = sorted(zip(capital, profits))
        
        max_heap = [] 
        idx = 0
        n = len(projects)
        
        for _ in range(k):
            while idx < n and projects[idx][0] <= W:
                heapq.heappush(max_heap, -projects[idx][1])
                idx += 1
            
            if not max_heap:
                break
            
            W += -heapq.heappop(max_heap)
        
        return W
