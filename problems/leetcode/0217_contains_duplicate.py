# 217. Contains Duplicate (Easy) - https://leetcode.com/problems/contains-duplicate/
# Solution 1: keep seen values in a dict, return True when one appears again, O(n)

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        timesAppeared = {}
        for i in range(len(nums)):
            if nums[i] in timesAppeared:
                return True

            timesAppeared[nums[i]] = 1
        else:
            return False


# Solution 2: a set removes duplicates, so compare lengths, O(n)

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        setNums = set(nums)
        return not(len(setNums) == len(nums))
