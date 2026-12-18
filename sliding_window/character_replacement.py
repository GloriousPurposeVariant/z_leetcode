from collections import defaultdict


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        freq_map = defaultdict(int)
        max_freq = 0
        res = 0
        for r in range(len(s)):
            freq_map[s[r]] += 1
            max_freq = max(max_freq, freq_map[s[r]])

            while r - l + 1 - max_freq > k:
                freq_map[s[l]] -= 1
                l += 1

            res = max(res, r - l + 1)
        return res


sol = Solution()
print(sol.characterReplacement("ABAB", 2))  # 4
print(sol.characterReplacement("AABABBA", 1))  # 4
