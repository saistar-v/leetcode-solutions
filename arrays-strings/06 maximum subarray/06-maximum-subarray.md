# 06. Maximum Subarray

- **LeetCode Number:** 53
- **Difficulty:** Medium
- **Topic:** Array, Dynamic Programming, Kadane's Algorithm
- **Language:** Python 3

## Problem
Find the contiguous subarray with the largest sum and return that sum.

## Solution
```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current = nums[0]
        maximum = nums[0]

        for num in nums[1:]:
            current = max(num, current + num)
            maximum = max(maximum, current)

        return maximum
```

## Example
- **Input:** `[-2,1,-3,4,-1,2,1,-5,4]`
- **Output:** `6`
- **Explanation:** The subarray `[4,-1,2,1]` has the largest sum, which is `6`.

## Complexity
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)