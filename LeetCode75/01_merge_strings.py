# 1768. Merge Strings Alternately


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n = len(word2)
        idx = 0
        parts: list[str] = []
        for idx, ltr in enumerate(word1):
            parts.append(ltr)
            if idx < n:
                parts.append(word2[idx])
        if idx < n - 1:
            for ltr in word2[idx + 1 :]:
                parts.append(ltr)

        return "".join(parts)


sol = Solution()
print(sol.mergeAlternately("abc", "pqr"))
print(sol.mergeAlternately("ab", "pqrs"))
print(sol.mergeAlternately("", ""))
print(sol.mergeAlternately(" ", "p"))
print(sol.mergeAlternately("ssss", "pqr"))
print(sol.mergeAlternately("a", "bc"))
print(sol.mergeAlternately("ab", "c"))
print(sol.mergeAlternately("c", "abc"))
print(sol.mergeAlternately("", "abc"))
