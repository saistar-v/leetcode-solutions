
def twoSum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]


# Test Case 1
nums = [2, 7, 11, 15]
target = 9
print(twoSum(nums, target))

# Test Case 2
nums = [3, 2, 4]
target = 6
print(twoSum(nums, target))
