# 9. Palindrome Number (Easy) - https://leetcode.com/problems/palindrome-number/
# Solution 1: put the digits in two lists, reverse one and compare, O(n)

class Solution:
    def isPalindrome(self, x: int) -> bool:
        X = []
        reversed_X = []
        for i in str(x):
            X.append(i)
            reversed_X.append(i)

        reversed_X.reverse()

        return X == reversed_X


# Solution 2: compare the string with its reverse using a negative slicing step, O(n)

class Solution:
    def isPalindrome(self, x: int) -> bool:
        str_x = str(x)
        return str_x[:] == str_x[-1::-1]
