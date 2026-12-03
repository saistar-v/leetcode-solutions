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