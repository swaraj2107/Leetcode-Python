import random

class RandomizedCollection:
    def __init__(self):
        self.nums = []
        self.index_map = {}

    def insert(self, val: int) -> bool:
        present = val in self.index_map and len(self.index_map[val]) > 0
        
        idx = len(self.nums)
        self.nums.append(val)
        
        if val not in self.index_map:
            self.index_map[val] = []

        self.index_map[val].append(idx)
        
        return not present

    def remove(self, val: int) -> bool:
        if val not in self.index_map or len(self.index_map[val]) == 0:
            return False

        idx = self.index_map[val].pop()

        if not self.index_map[val]:
            del self.index_map[val]
        
        if idx == len(self.nums) - 1:
            self.nums.pop()
        
        else:
            last_val = self.nums[-1]
            self.nums[idx] = last_val
            
            last_indices = self.index_map[last_val]
            
            old_last_idx = len(self.nums) - 1
        
            try:
                last_indices.remove(old_last_idx)
            
            except ValueError:
                pass
            
            last_indices.append(idx)
            
            self.nums.pop()
        
        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)
