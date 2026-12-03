# 09. Move Zeroes

- LeetCode Number: 283
- Difficulty: Easy
- Topic: Array, Two Pointers
- Language: Python 3

## Problem
Move all zeroes to the end of the array while maintaining the order of non-zero elements.

## Solution
Use a position variable to place all non-zero elements first, then fill the remaining positions with zeroes.

## Example
Input: [0, 1, 0, 3, 12]

Output: [1, 3, 12, 0, 0]

## Complexity
- Time Complexity: O(n)
- Space Complexity: O(1)