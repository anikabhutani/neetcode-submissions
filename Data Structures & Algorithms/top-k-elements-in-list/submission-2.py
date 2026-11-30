class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        for i in nums:
            hashmap[i] = hashmap.get(i, 0) + 1
        
        minHeap = []
        for val in hashmap.keys():
            heapq.heappush(minHeap, (hashmap[val], val))
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        
        result = []
        for i in range(k):
            result.append(heapq.heappop(minHeap)[1])
        return result
