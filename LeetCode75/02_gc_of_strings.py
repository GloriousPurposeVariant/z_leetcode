# 1071. Greatest Common Divisor of Strings
import math


class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        max_len = math.gcd(len(str1), len(str2))
        return "".join(str1[:max_len])


sol = Solution()
print(sol.gcdOfStrings("ABCABC", "ABC"))  # ABC
print(sol.gcdOfStrings("ABABAB", "ABAB"))  # AB
print(sol.gcdOfStrings("LEET", "CODE"))  # ""
print(sol.gcdOfStrings("AAAAAB", "AAA"))  # ""
