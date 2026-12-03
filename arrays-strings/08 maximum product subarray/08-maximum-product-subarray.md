# 08. Maximum Product Subarray

- **LeetCode Number:** 152
- **Difficulty:** Medium
- **Topic:** Array, Dynamic Programming
- **Language:** Python 3

## Problem
Find the contiguous subarray with the largest product and return that product.

## Solution
```python
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maximum = nums[0]
        minimum = nums[0]
        result = nums[0]

        for num in nums[1:]:
            if num < 0:
                maximum, minimum = minimum, maximum

            maximum = max(num, maximum * num)
            minimum = min(num, minimum * num)

            result = max(result, maximum)

        return result
```

## Example
- **Input:** `[2,3,-2,4]`
- **Output:** `6`
- **Explanation:** The subarray `[2,3]` has the largest product.

## Complexity
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)