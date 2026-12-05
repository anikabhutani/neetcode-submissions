class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0
        maxHeap = [-x for x in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) >= 2:
            first = -1 * heapq.heappop(maxHeap)
            second = -1 * heapq.heappop(maxHeap)
            if first == second:
                continue
            heapq.heappush(maxHeap, -1 * abs(first - second))
        
        if not maxHeap:
            return 0
        return -1 * maxHeap[0]
