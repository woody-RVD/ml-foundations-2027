# 1. Two Sum (Easy) - https://leetcode.com/problems/two-sum/
# Solution 1: check every pair with nested loops, O(n^2)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for idx1 in range(len(nums)):
            indice1 = nums[idx1]
            indice2 = target - indice1

            for idx2 in range(len(nums)):
                if nums[idx2] == indice2 and idx1 != idx2:
                    return (idx1, idx2)
