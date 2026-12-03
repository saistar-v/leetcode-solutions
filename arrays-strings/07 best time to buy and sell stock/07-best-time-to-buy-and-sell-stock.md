# 07. Best Time to Buy and Sell Stock

- **LeetCode Number:** 121
- **Difficulty:** Easy
- **Topic:** Array, Two Pointers, Greedy
- **Language:** Python 3

## Problem
Given an array of stock prices, find the maximum profit by buying once and selling later.

## Solution
```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0

        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)

        return max_profit
```

## Example
- **Input:** `[7,1,5,3,6,4]`
- **Output:** `5`
- **Explanation:** Buy at 1 and sell at 6. Profit = 5.

## Complexity
- **Time Complexity:** O(n)
- **Space Complexity:** O(1)