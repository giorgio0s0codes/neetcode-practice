"""
739. Daily Temperatures
https://leetcode.com/problems/daily-temperatures/

Approach:
    Monotonic decreasing stack of indices of days still waiting for a warmer
    day. When today is warmer than the day on top of the stack, pop it and
    its answer is the distance between the two days.

Time:  O(n)  (each index is pushed and popped once)
Space: O(n)
"""


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        ans = [0] * n
        stack = []

        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev_day = stack.pop()
                ans[prev_day] = i - prev_day
            stack.append[day]

        return ans


if __name__ == "__main__":
    s = Solution()
    print(s.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))  # [1, 1, 4, 2, 1, 1, 0, 0]
    print(s.dailyTemperatures([30, 40, 50, 60]))                  # [1, 1, 1, 0]
    print(s.dailyTemperatures([30, 60, 90]))                      # [1, 1, 0]
