class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            hashmap[nums[i]] = i
        
        for i in range(len(nums)):
            if hashmap.get(target - nums[i]) and i != hashmap[target - nums[i]]:
                if i < hashmap[target - nums[i]]:
                    return [i, hashmap[target - nums[i]]]
                return [hashmap[target - nums[i]], i]
        