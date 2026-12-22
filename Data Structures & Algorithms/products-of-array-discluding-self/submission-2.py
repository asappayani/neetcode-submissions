
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        suffix = [1]
        
        n = len(nums)
        ans = []

        for i in range(n):
            prefix.append(prefix[-1] * nums[i])
            suffix.append(suffix[-1] * nums[n-1-i])

        for i in range(n):
            if i == 0:
                ans.append(suffix[n-1])
            elif i == n - 1:
                ans.append(prefix[i])
            else:
                ans.append(prefix[i] * suffix[n-i-1])
        
        return ans