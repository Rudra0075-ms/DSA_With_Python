# Contains Duplicate
# LeetCode Problem 217
# Time Complexity: O(n) average
# Space Complexity: O(n)


class Solution:
    def containsDuplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True

            seen.add(num)

        return False
