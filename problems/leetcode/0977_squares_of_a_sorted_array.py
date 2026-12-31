# 977. Squares of a Sorted Array (Easy) - https://leetcode.com/problems/squares-of-a-sorted-array/
# Solution 1: square every number with a list comprehension, then sort, O(n log n) time, O(n) space

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        listSquared = [x**2 for x in nums]
        listSquared.sort()
        return listSquared


# Solution 2: two pointers from both ends, fill the result from the back with the larger square, O(n) time, O(n) space

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        nums_copy = [0] * len(nums)

        i = 0
        j = len(nums) -1
        idx = len(nums) -1
        while i <= j:
            if nums[i]**2 > nums[j]**2:
                nums_copy[idx] = nums[i]**2
                idx -= 1
                i +=1
            else:
                nums_copy[idx] = nums[j]**2
                idx -= 1
                j -=1
        return nums_copy