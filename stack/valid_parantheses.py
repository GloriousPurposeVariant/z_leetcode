class Solution:
    def isValid(self, s: str) -> bool:
        key_map = {
            ']': '[',
            '}': '{',
            ')': '('
        }
        seen_stack = []
        for char in s:
            if char in key_map.keys():
                if not seen_stack or key_map[char] != seen_stack[-1]:
                    return False
                seen_stack.pop()
            else:
                seen_stack.append(char)
        return not seen_stack


sol = Solution()
print(sol.isValid("()"))  # True
print(sol.isValid("()[]{}"))  # True
print(sol.isValid("(]"))  # False
print(sol.isValid("([])"))  # True
print(sol.isValid("([)]"))  # False