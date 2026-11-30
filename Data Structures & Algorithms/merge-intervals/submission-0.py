class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda pair: pair[0])
        result = [intervals[0]]
        for i in intervals[1:]:
            if i[0] <= result[-1][1]:
                result[-1][1] = max(i[1], result[-1][1])
            else:
                result.append(i)
        
        return result