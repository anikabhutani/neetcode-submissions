class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_indices = sorted(range(len(position)), key=lambda x: position[x], reverse=True)
        
        total = 0
        curr_time = 0

        for i in sorted_indices:
            t = (target - position[i]) / speed[i]
            if t > curr_time:
                curr_time = t
                total += 1
                        
        return total

