"""
347. Top K Frequent Elements
https://leetcode.com/problems/top-k-frequent-elements/

Approach:
    Bucket sort by frequency. Count each number, then put it in the bucket
    whose index is its frequency (a frequency can't exceed len(nums)). Walk
    the buckets from highest to lowest frequency and collect numbers until
    we have k.

Time:  O(n)
Space: O(n)
"""

from collections import Counter
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        # Index represents frequency (0 to len(nums))
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, freq in count.items():
            buckets[freq].append(num)

        res = []
        # Iterate from highest possible frequency down to 1
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                res.append(num)
                if len(res) == k:   
                    return res


if __name__ == "__main__":
    s = Solution()
    print(s.topKFrequent([1, 1, 1, 2, 2, 3], 2))  # [1, 2]
    print(s.topKFrequent([1], 1))                  # [1]
