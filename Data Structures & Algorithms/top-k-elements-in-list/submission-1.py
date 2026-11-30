class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            counts[n] = 1 + counts.get(n, 0)
        for n in counts:
            freq[counts[n]].append(n)
        
        result = []
        c = 0
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                result.append(num)
                c += 1
                if c == k:
                    return result