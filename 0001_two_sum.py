"""
Leetcode 1: Two Sum (Easy)
Time  Complexity: O(n)
Space Complexity: O(n)
"""

def two_sum(nums: list,target: int) -> list:
    seen = {}

    for i, x in enumerate(nums):
        needed = target - x
        if needed in seen:
            return [seen[needed], i]
        seen[x] = i

if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9 
    result = two_sum(nums, target)
    print(result)