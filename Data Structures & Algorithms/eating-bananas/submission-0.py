class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        result = -1

        while left <= right:
            k = left + ((right - left) // 2)
            total = 0
            for x in piles:
                total += math.ceil(x / k)
            
            if total <= h:
                result = k
                right = k - 1
            else:
                left = k + 1
        
        return result