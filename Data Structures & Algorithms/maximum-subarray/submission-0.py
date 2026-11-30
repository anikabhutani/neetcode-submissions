class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = nums[0]
        curr = nums[0]
        for i in nums[1:]:
            curr = max(i, curr + i)
            best = max(curr, best)
        return best