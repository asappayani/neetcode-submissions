class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        iterate through nums

        for each num i, we will use two pointers to find the two other numbers j, k, that will add to num i s.t. = 0
        add that triplet to answer set

        [-4, -1, -1, 0, 1, 2] = nums sorted, O(nlogn) using .sort() 

        i = 0, num[i] = -4:
        -3 < 0, move left pointer forward
        -2 < 0, move left pointer forward
        -1 < 0, move left pointer forward, but l < r, so we move on to next num i

        i = 1, num[i] = -1:
        0 = 0, add to answer set

        i = 2, num[i] = -1:
        1 > 0, move right pointer backward
        0 = 0, add to answer set

        i = 3, num[i] = 0
        3 > 0, move right pointer backward, but l = r so next num

        i = 4, num[i] = 1:
        l = r, so next num

        turn answer set into list at end, then return
        """

        ans = []

        nums.sort()

        for i in range(len(nums)):
            l, r = i + 1, len(nums) - 1

            while l < r:
                tsum = nums[i] + nums[l] + nums[r]

                if tsum < 0:
                    l += 1
                elif tsum > 0:
                    r -= 1
                else:
                    triplet = [nums[i], nums[l], nums[r]]
                    l += 1
                    r -= 1

                    if triplet not in ans:
                        ans.append(triplet)
            
        return ans