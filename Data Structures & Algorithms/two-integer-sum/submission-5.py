from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = defaultdict(int) #key = target - num = pair, value = index

        for i in range(len(nums)):
            if nums[i] in hashmap:
                return [hashmap[nums[i]], i]

            hashmap[target-nums[i]] = i