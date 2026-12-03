# 05. Product of Array Except Self

- **LeetCode Number:** 238
- **Difficulty:** Medium
- **Topic:** Arrays, Prefix and Suffix Products
- **Language:** Python 3

## Problem
Given an integer array `nums`, return an array where each element is the product of all elements except itself.

## Solution
```python
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            result[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]

        return result
```

## Example
- Input: `[1, 2, 3, 4]`
- Output: `[24, 12, 8, 6]`

## Complexity
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) extra space, excluding the output array.