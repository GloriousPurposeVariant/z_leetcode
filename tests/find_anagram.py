from collections import Counter


class Solution:
    def findAnagrams(self, s, p):
        p_map = Counter(p)
        s_map = Counter()
        l = 0
        res = []
        for i, r in enumerate(s):
            s_map[r] += 1
            if i - l + 1 > len(p):
                s_map[s[l]] -= 1
                if not s_map[s[l]]:
                    del s_map[s[l]]
                l += 1
            if s_map == p_map:
                res.append(l)
        return res


sol = Solution()
print(sol.findAnagrams("cbaebabacd", "abc"))
print(sol.findAnagrams("abab", "ab"))
