# 345. Reverse Vowels of a String
class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = {"a", "e", "i", "o", "u"}
        vowel_stack = [char for char in s if char.lower() in vowels]
        res = []
        for i in range(len(s)):
            char = s[i]
            if char.lower() in vowels:
                char = vowel_stack.pop()
            res.append(char)
        return "".join(res)


class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = {"a", "e", "i", "o", "u"}
        res = list(s)
        l, r = 0, len(s) - 1
        while l < r:
            if s[l].lower() in vowels and s[r].lower() in vowels:
                res[l] = s[r]
                res[r] = s[l]
                l+= 1
                r -=1
            elif s[l].lower() in vowels and not s[r].lower() in vowels:
                r -=1
            elif not s[l].lower() in vowels and s[r].lower() in vowels:
                l +=1
            else:
                l+= 1
                r -=1
        return "".join(res)


sol = Solution()
print(sol.reverseVowels("IceCreAm"))  # AceCreIm
print(sol.reverseVowels(" "))
print(sol.reverseVowels(""))
print(sol.reverseVowels("leetcode"))  # leotcede
