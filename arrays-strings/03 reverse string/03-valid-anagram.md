# 03. Valid Anagram

- **LeetCode Number:** 242
- **Difficulty:** Easy
- **Topic:** Hash Table, Sorting, String
- **Language:** Python 3

## Problem
Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`. Otherwise, return `false`.

## Solution
```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s) == sorted(t)
```

## Example
- **Input:** `s = "anagram", t = "nagaram"`
- **Output:** `true`

## Explanation
Sorting both strings puts their characters in the same order. If they match, they are anagrams.

## Complexity
- **Time Complexity:** O(n log n)
- **Space Complexity:** O(n)