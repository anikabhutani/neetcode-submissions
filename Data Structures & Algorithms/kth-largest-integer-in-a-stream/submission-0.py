class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.minHeap = []
        self.k = k

        for n in nums:
            self.add(n)

    def add(self, val: int) -> int:
        if len(self.minHeap) >= self.k:
            if self.minHeap[0] < val:
                heapq.heappop(self.minHeap)
                heapq.heappush(self.minHeap, val)
        else:
            heapq.heappush(self.minHeap, val)
        
        return self.minHeap[0]
