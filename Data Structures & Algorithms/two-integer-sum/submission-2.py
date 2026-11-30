class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = {}
        for i, n in enumerate(nums):
            if target - n in result:
                if n >= target - n:
                    return [result[target - n], i]
                return [result[target - n], i]
            result[n] = i