"""
20. Valid Parentheses
https://leetcode.com/problems/valid-parentheses/

Approach:
    Push every opening bracket on a stack. When a closing bracket shows up,
    the top of the stack must be its matching opener, otherwise the string
    is invalid.

Time:  O(n)
Space: O(n)
"""


class Solution:
    def isValid(self, s: str) -> bool:



if __name__ == "__main__":
    s = Solution()
    print(s.isValid("()"))      # True
    print(s.isValid("()[]{}"))  # True
    print(s.isValid("(]"))      # False
    print(s.isValid("(("))      # False
