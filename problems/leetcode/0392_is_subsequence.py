# 392. Is Subsequence (Easy) - https://leetcode.com/problems/is-subsequence/
# Solution 1: two pointers, i scans t and j moves only when s[j] is found, O(n) time, O(1) space


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        j = 0

        for i in range(len(t)):
            if j >= len(s):
                return True
            if s[j] == t[i]:
                j += 1
        return j == len(s)
                