from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = defaultdict(int) #key = target - num = pair, value = index

        for i in range(len(nums)):
            if nums[i] in hashmap:
                lower_idx = min(i, hashmap[nums[i]])
                higher_idx = max(i, hashmap[nums[i]])
                return [lower_idx, higher_idx]

            hashmap[target-nums[i]] = i