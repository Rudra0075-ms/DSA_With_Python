# Contains Duplicate
# LeetCode Problem 217
# Time Complexity: O(n) average
# Space Complexity: O(n)

def containsDuplicate(n):

    unique_num = set(n)

    return len(unique_num) != len(n)

n = [1,2,3,1]    

res = containsDuplicate(n)

print(res)
