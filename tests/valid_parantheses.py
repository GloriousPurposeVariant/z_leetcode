class Solution:
    def isValid(self, s: str) -> bool:
        key_map = {
            ']': '[',
            '}': '{',
            ')': '('
        }
        stack = []
        for char in s:
            if char in key_map.keys():
                if not stack or stack and key_map[char] != stack[-1]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(char)

        return not stack


sol = Solution()
print(sol.isValid("()"))  # True
print(sol.isValid("()[]{}"))  # True
print(sol.isValid("(]"))  # False
print(sol.isValid("([])"))  # True
print(sol.isValid("([)]"))  # False
