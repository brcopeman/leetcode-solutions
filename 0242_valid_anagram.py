"""
Leetcode 242: Valid Anagram (Easy)
Approach: <one or two lines>
Time  Complexity: O(n)
Space Complexity: O(n)
"""
def isAnagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    count1 = {}
    count2 = {}
    for char in s:
        count1[char] = count1.get(char, 0) + 1
    for char in t:
        count2[char] = count2.get(char, 0) + 1
    return count2 == count1

if __name__ == "__main__":
    s = "anagram"
    t = "nagaram"
    e = isAnagram(s, t)
    print(e)