class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #create array of tuples with each (negative dist, x, y)

        tuples = []
        for x, y in points:
            dist = -1 * ((x * x) + (y * y))
            tuples.append((dist, x, y))
        
        #create max heap
        #iterate through array of tuples to build max heap, max size k

        maxHeap = []
        for dist, x, y in tuples:
            if len(maxHeap) < k:
                heapq.heappush(maxHeap, (dist, x, y))
            elif maxHeap[0][0] < dist:
                heapq.heappop(maxHeap)
                heapq.heappush(maxHeap, (dist, x, y))

        #build result array
        result = []

        #currd, currx, curry = i (for i in maxHeap)
        for i in maxHeap:
            currd, currx, curry = i
            result.append([currx, curry])

        return result
