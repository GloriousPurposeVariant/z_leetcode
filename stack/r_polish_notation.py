class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        valid_operands = ["/", "*", "+", "-"]
        stack = []
        for token in tokens:
            if token in valid_operands:
                v1, v2 = stack.pop(), stack.pop()
                total = int(eval(f"{v2} {token} {v1}"))
                stack.append(total)
            else:
                stack.append(token)
        return int(stack[0])

# ["2","1","+","3","*"]
sol = Solution()
print(sol.evalRPN(["2","1","+","3","*"]))