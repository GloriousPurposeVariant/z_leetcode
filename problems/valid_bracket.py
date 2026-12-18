def balanced(text: str) -> bool:
    bracket_map = {"}": "{", "]": "[", ")": "("}
    brackets = "".join(char for char in text if char in bracket_map.keys() | bracket_map.values())
    stack = []
    for bracket in brackets:
        if bracket in bracket_map:
            if not stack: return False
            else:
                if stack[-1] == bracket_map[bracket]:
                    stack.pop()
                else: return False
        else:
            stack.append(bracket)
                    
    return not stack

print(balanced("print(x[0] + {a: 1})")) # True
print(balanced("(a + b]")) # False
print(balanced("((")) # False
print(balanced("no brackets here")) # True