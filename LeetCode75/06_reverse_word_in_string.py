# 151. Reverse Words in a String
class Solution:
    def reverseWords(self, s: str) -> str:
        return " ".join([char for char in reversed(s.split())])

sol = Solution()
print(sol.reverseWords("  hello    world  "))
