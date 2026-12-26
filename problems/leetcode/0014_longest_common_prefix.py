# 14. Longest Common Prefix (Easy) - https://leetcode.com/problems/longest-common-prefix/
# Solution 1: compare one character at a time up to the shortest length, stop at the first mismatch, O(n*m)

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        output = ""

        for i in range(min(map(len, strs))):
            compareChar = strs[0][i]
            include = True
            for item_idx in range(len(strs)):
                if strs[item_idx][i] != compareChar:
                    return output

            if include:
                output += compareChar
        return output
