from collections import defaultdict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_map = defaultdict(int)
        t_map = defaultdict(int)
        for i in range(len(s)):
            s_map[s[i]] += 1
            t_map[t[i]] += 1
        return s_map == t_map

sol = Solution()
print(sol.isAnagram("anagram", "nagaram"))  # [0, 1]
print(sol.isAnagram("rat", "car"))  # [0, 1]
