# 27. Remove Element (Easy) - https://leetcode.com/problems/remove-element/
# Solution 1: two pointers, i scans and result marks where the next kept value goes, O(n) time, O(1) space



class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        result = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[result] = nums[i]
                result += 1
        
        return result