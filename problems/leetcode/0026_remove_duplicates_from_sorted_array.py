# 26. Remove Duplicates from Sorted Array (Easy) - https://leetcode.com/problems/remove-duplicates-from-sorted-array/
# Solution 1: two pointers, i scans and j marks where the next unique value goes, the last element is written after the loop, O(n) time, O(1) space

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        j = 0
        for i in range(len(nums)-1):
            if nums[i] < nums[i+1]:
                nums[j] = nums[i]
                j += 1
        nums[j] = nums[-1]

        return j+1
