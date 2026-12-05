class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        result = [0] * len(arr)
        rightMax = -1

        for i in range(len(arr) - 1, -1, -1):
            result[i] = rightMax
            rightMax = max(arr[i], rightMax)
        
        return result