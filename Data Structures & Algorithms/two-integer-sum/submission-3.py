class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = {}
        for i in range(len(nums)):
            if target - nums[i] in result:
                if i < result[target - nums[i]]:
                    return [i, result[target - nums[i]]]
                return [result[target - nums[i]], i]
            result[nums[i]] = i
        