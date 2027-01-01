
# Two Sum
# LeetCode Problem 1
# Time Complexity: O(n)
# Space Complexity: O(n)

def twoSum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return []


# Test case
nums = [2, 7, 11, 15]
target = 9

result = twoSum(nums, target)

print("Input:", nums)
print("Target:", target)
print("Output:", result)
