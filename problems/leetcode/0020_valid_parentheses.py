# 20. Valid Parentheses (Easy) - https://leetcode.com/problems/valid-parentheses/
# Solution 1: push opening brackets onto a stack, pop when a closing bracket matches the top, O(n) time, O(n) space

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracket_Pairs = {'(' : ')', '{': '}', '[':']'}
        for char in s:
            if char in bracket_Pairs:
                stack.append(char)
            else:
                if stack != [] and bracket_Pairs.get(stack[-1]) == char:
                    stack.pop()
                else:
                    return False
        return stack == []


# Solution 2: same idea, flattened with elif, if stack and [ ] instead of get

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracket_Pairs = {'(' : ')', '{': '}', '[':']'}
        for char in s:
            if char in bracket_Pairs:
                stack.append(char)
            elif stack and bracket_Pairs[stack[-1]] == char:
                stack.pop()
            else:
                return False
        return stack == []
