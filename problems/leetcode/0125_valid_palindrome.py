# 125. Valid Palindrome (Easy) - https://leetcode.com/problems/valid-palindrome/
# Solution 1: keep only letters and digits in lowercase, compare with a reversed copy, O(n) time, O(n) space

class Solution:
    def isPalindrome(self, s: str) -> bool:
        afterRemoval = []
        for char in s:
            if char.isalnum() == True:
                afterRemoval.append(char.lower())
        afterRemoval_reversed = afterRemoval.copy()
        afterRemoval_reversed.reverse()

        return afterRemoval == afterRemoval_reversed


# Solution 2: two pointers from both ends, skip non-alphanumeric characters, O(n) time, O(1) space

class Solution:
    def isPalindrome(self, s: str) -> bool:
        l_idx = 0
        r_idx = len(s) -1

        while l_idx <= r_idx:
            if s[l_idx].isalnum() == False:
                l_idx += 1
                continue
            if s[r_idx].isalnum() == False:
                r_idx -= 1
                continue
            if s[l_idx].lower() != s[r_idx].lower():

                return False
            l_idx += 1
            r_idx -= 1

        return True
