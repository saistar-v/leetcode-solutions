# 02. Reverse String

- **LeetCode Number:** 344
- **Difficulty:** Easy
- **Topic:** Two Pointers, String
- **Language:** Python 3

## Problem
Reverse the input string in place.

## Solution
```python
class Solution:
    def reverseString(self, s: List[str]) -> None:
        s.reverse()
```

## Example
- **Input:** `["h","e","l","l","o"]`
- **Output:** `["o","l","l","e","h"]`

## Complexity
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) auxiliary space