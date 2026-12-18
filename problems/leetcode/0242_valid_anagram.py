# 242. Valid Anagram (Easy) - https://leetcode.com/problems/valid-anagram/
# Solution 1: count the letters of s and t in two dicts and compare, O(n)

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic_S = {}
        dic_T = {}

        if len(s) == len(t):
            for i in range(len(s)):
                if s[i] in dic_S:
                    dic_S[s[i]] += 1
                else:
                    dic_S[s[i]] = 1
                if t[i] in dic_T:
                    dic_T[t[i]] += 1
                else:
                    dic_T[t[i]] = 1

            return dic_S == dic_T

        return False


# Solution 2: dict.get(key, 0) + 1 and an early length check (guard clause), O(n) time, O(1) space

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic_S = {}
        dic_T = {}

        if len(s) != len(t): return False

        for i in range(len(s)):
            dic_S[s[i]] = dic_S.get(s[i], 0) + 1
            dic_T[t[i]] = dic_T.get(t[i], 0) + 1

        return dic_S == dic_T
