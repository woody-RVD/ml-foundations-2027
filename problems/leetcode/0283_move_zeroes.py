# 283. Move Zeroes (Easy) - https://leetcode.com/problems/move-zeroes/
# Solution 1: when a 0 is found, remove the first 0 and append a 0 at the end, O(n^2) time (remove is O(n)), O(1) space

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        for i in range(len(nums)):
            if nums[i] == 0:
                nums.remove(0)
                nums.append(0)
