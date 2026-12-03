# 04. Contains Duplicate

- **LeetCode Number:** 217
- **Difficulty:** Easy
- **Topic:** Arrays, Hash Set
- **Language:** Python 3

## Problem
Given an integer array `nums`, return `true` if any value appears at least twice. Otherwise, return `false`.

## Solution
```python
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))
```

## Explanation
- `set(nums)` removes duplicate values.
- `len(nums)` gives the original number of elements.
- `len(set(nums))` gives the number of unique elements.
- If the lengths are different, duplicates exist.

## Complexity
- **Time Complexity:** O(n) average
- **Space Complexity:** O(n)