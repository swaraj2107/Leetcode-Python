class Solution:
    def pancakeSort(self, arr: list[int]) -> list[int]:
        n = len(arr)
        flips = []
        
        for current_end in range(n - 1, 0, -1):
            max_idx = arr.index(max(arr[:current_end + 1]))
            
            if max_idx == current_end:
                continue
            
            if max_idx > 0:
                arr[:max_idx + 1] = reversed(arr[:max_idx + 1])
                flips.append(max_idx + 1)
            
            arr[:current_end + 1] = reversed(arr[:current_end + 1])
            flips.append(current_end + 1)
            
        return flips
