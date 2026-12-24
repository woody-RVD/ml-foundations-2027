# 13. Roman to Integer (Easy) - https://leetcode.com/problems/roman-to-integer/
# Solution 1: put the two-letter pairs (IV, IX, ...) in the dict too, move 2 steps for a pair or 1 step with while, O(n)

class Solution:
    # IV = 4, IX = 9
    # XL = 40, XC = 90
    # CD = 400, CM = 900
    def romanToInt(self, s: str) -> int:
        romanToNum = {
            "I": 1, "V":5, "X":10, "L":50, "C":100, "D": 500, "M":1000, "IV":4, "IX":9, "XL":40, "XC":90, "CD":400, "CM":900
        }
        result = 0
        i = 0
        while i < len(s):
            if i < len(s)-1:
                if s[i] + s[i+1] in romanToNum:
                    result += romanToNum.get(s[i] + s[i+1])
                    i += 2
                else:
                    result += romanToNum.get(s[i])
                    i += 1
            else:
                result += romanToNum.get(s[i])
                i += 1
        return result
