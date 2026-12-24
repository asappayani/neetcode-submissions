class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        find the largest num < target in numbers, set that as right pointer
        set left pointer at beginning

        if sum of numbers[left] and numbers[right] is > target, decrement right p
        if < target, increment left p

        if equal target, then return [left + 1, right + 1]
        """

        l = 0
        r = len(numbers) - 1
        
        
        while l < r:
            twoSum = numbers[l] + numbers[r]

            if twoSum > target:
                r -= 1
            elif twoSum < target:
                l += 1
            else:
                break
        
        return [l + 1, r + 1]   

